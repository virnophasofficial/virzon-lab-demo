import flet as ft


def main(page: ft.Page):
    page.title = "Virzon Lab"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 24
    page.scroll = ft.ScrollMode.AUTO

    test_count = 0

    result = ft.Text(
        "Belum ada pengujian. Tekan tombol di bawah.",
        size=15,
    )

    def run_python_test(e):
        nonlocal test_count
        test_count += 1

        result.value = (
            "BERHASIL! Python berjalan di dalam aplikasi Android.\n"
            f"Pengujian ke-{test_count} selesai."
        )
        result.color = ft.Colors.GREEN_400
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
                        "Python Android Demo • v0.1.0",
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
                        "Ini adalah aplikasi percobaan yang dibuat "
                        "menggunakan Python dan Flet.",
                        size=15,
                    ),
                    ft.Container(height=8),
                    ft.ElevatedButton(
                        "JALANKAN TES PYTHON",
                        icon=ft.Icons.PLAY_ARROW,
                        on_click=run_python_test,
                    ),
                    ft.Container(
                        content=result,
                        padding=16,
                        border=ft.Border.all(1, ft.Colors.GREY_700),
                        border_radius=12,
                    ),
                    ft.Text(
                        "Demo lokal: tombol ini menjalankan fungsi Python "
                        "di perangkat setelah aplikasi terpasang.",
                        size=12,
                        color=ft.Colors.GREY_500,
                    ),
                ],
                spacing=16,
            )
        )
    )


ft.run(main)
