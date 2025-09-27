choice = input("What do you want to download? A single song or a playlist? ")

if choice == "single":
    import single
elif choice == "playlist":
    import playlist
elif choice == "soundcloud":
    import soundcloud
    soundcloud.main()
elif choice == "soundcloudv2":
    import soundcloudv2
    soundcloudv2.main()