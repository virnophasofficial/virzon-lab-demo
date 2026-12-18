
import flet as ft


def main(page: ft.Page):
    page.title = "Virzon Lab"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 24
    page.scroll = ft.ScrollMode.AUTO

    test_count = 0

    # Area hasil pengujian Python
    result = ft.Text(
        "Belum ada pengujian.",
        size=14,
    )

    # Area hasil penghitung teks
    text_result = ft.Text(
        "Masukkan teks, lalu tekan ANALISIS TEKS.",
        size=14,
    )

    # Kolom untuk memasukkan teks
    text_input = ft.TextField(
        label="Masukkan teks di sini",
        hint_text="Ketik atau tempel teks yang ingin dihitung...",
        multiline=True,
        min_lines=3,
        max_lines=5,
    )

    # Fitur 1: Tes fungsi Python
    def run_python_test(e):
        nonlocal test_count
        test_count += 1

        result.value = (
            "BERHASIL! Python berjalan di dalam aplikasi Android.\n"
            f"Pengujian ke-{test_count} selesai."
        )
        result.color = ft.Colors.GREEN_400
        page.update()

    # Fitur 2: Penghitung teks
    def analyze_text(e):
        content = text_input.value or ""

        if not content.strip():
            text_result.value = "Silakan masukkan teks terlebih dahulu."
            text_result.color = ft.Colors.ORANGE_400
            page.update()
            return

        character_count = len(content)
        word_count = len(content.split())
        line_count = len(content.splitlines())

        text_result.value = (
            "ANALISIS BERHASIL!\n\n"
            f"Jumlah karakter : {character_count}\n"
            f"Jumlah kata     : {word_count}\n"
            f"Jumlah baris    : {line_count}"
        )
        text_result.color = ft.Colors.GREEN_400
        page.update()

    # Fitur 3: Reset aplikasi
    def reset_all(e):
        nonlocal test_count

        test_count = 0
        result.value = "Belum ada pengujian."
        result.color = None

        text_input.value = ""
        text_result.value = "Masukkan teks, lalu tekan ANALISIS TEKS."
        text_result.color = None

        page.update()

    page.add(
        ft.SafeArea(
            content=ft.Column(
                controls=[
                    ft.Text(
                        "VIRZON LAB",
                        size=30,
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.Text(
                        "Python Android Demo • v0.2.0",
                        size=14,
                        color=ft.Colors.GREY_400,
                    ),
                    ft.Divider(),

                    ft.Text(
                        "Selamat datang!",
                        size=22,
                        weight=ft.FontWeight.W_600,
                    ),
                    ft.Text(
                        "Aplikasi percobaan Python yang berjalan "
                        "langsung di perangkat Android.",
                        size=15,
                    ),

                    ft.Divider(),

                    ft.Text(
                        "01 • PYTHON TEST",
                        size=16,
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.Button(
                        content="JALANKAN TES PYTHON",
                        on_click=run_python_test,
                    ),
                    ft.Container(
                        content=result,
                        padding=16,
                        border=ft.Border.all(
                            1, ft.Colors.GREY_700
                        ),
                        border_radius=12,
                    ),

                    ft.Divider(),

                    ft.Text(
                        "02 • TEXT ANALYZER",
                        size=16,
                        weight=ft.FontWeight.BOLD,
                    ),
                    text_input,
                    ft.Button(
                        content="ANALISIS TEKS",
                        on_click=analyze_text,
                    ),
                    ft.Container(
                        content=text_result,
                        padding=16,
                        border=ft.Border.all(
                            1, ft.Colors.GREY_700
                        ),
                        border_radius=12,
                    ),

                    ft.Divider(),

                    ft.Button(
                        content="RESET SEMUA",
                        on_click=reset_all,
                    ),

                    ft.Text(
                        "VIRZON LAB • ANDROID EXPERIMENT",
                        size=11,
                        color=ft.Colors.GREY_500,
                    ),
                ],
                spacing=16,
            )
        )
    )


if __name__ == "__main__":
    ft.run(main)
