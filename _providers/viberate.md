---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
api_count: 47
apis:
- description: Provides music analytics and data via REST endpoints.
  name: Viberate Music Data API
  slug: viberate-music-data-api
- baseURL: https://viberate.ams3.cdn.digitaloceanspaces.com
  baseurl_source: contract
  description: The Artist API from Viberate — 4 operation(s) for artist.
  name: Viberate Artist API
  phrasing_intents:
  - id: get_artist_advanced_search
    intent: Advanced search for artists by name
    question: How do I find an artist by name with fuzzy matching?
  - id: get_artist_by_channel_channelname_linkid
    intent: Find an artist by channel ID
    question: How do I look up an artist by their channel ID?
  - id: get_artist_search
    intent: Search artists by name
    question: How do I search artists by name with a simple query?
  - id: get_artist_viberate_chart
    intent: Get the Viberate Artist Chart
    question: Which artists rank highest on the Viberate Artist Chart?
  phrasing_ops: 4
  slug: viberate-artist-api
- baseURL: https://viberate.ams3.cdn.digitaloceanspaces.com
  baseurl_source: contract
  description: The Rate Limit API from Viberate — 1 operation(s) for rate limit.
  name: Viberate Rate Limit API
  phrasing_intents:
  - id: get_rate_limit_status
    intent: Check my current rate limit status
    question: How close am I to hitting my API rate limit?
  phrasing_ops: 1
  slug: viberate-rate-limit-api
- baseURL: https://viberate.ams3.cdn.digitaloceanspaces.com
  baseurl_source: contract
  description: The Share API from Viberate — 1 operation(s) for share.
  name: Viberate Share API
  phrasing_intents:
  - id: get_share_docs_logo_png
    intent: Get the share docs logo
    question: Where is the logo used on the share page?
  phrasing_ops: 1
  slug: viberate-share-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Airplay API from Viberate — 3 operation(s) for airplay.
  name: Viberate Airplay API
  phrasing_intents:
  - id: getArtistByUuidAirplaySpinsHistorical
    intent: Get an artist's weekly airplay spins
    question: How many times has an artist been played on the radio each week?
  - id: getArtistByUuidAirplaySpinsByCountry
    intent: Get an artist's airplay spins by country
    question: Which countries play an artist most on the radio?
  - id: getArtistByUuidAirplaySpinsByCity
    intent: Get an artist's airplay spins by city
    question: Which cities play an artist most on the radio?
  phrasing_ops: 3
  slug: viberate-airplay-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Airplay Track API from Viberate — 2 operation(s) for airplay track.
  name: Viberate Airplay Track API
  phrasing_intents:
  - id: getTrackByUuidAirplaySpinsHistorical
    intent: Get a track's weekly airplay spins
    question: How many times has a track been played on radio each week?
  - id: getTrackByUuidAirplaySpinsByCountry
    intent: Get a track's airplay spins by country
    question: Which countries play a track most on the radio?
  phrasing_ops: 2
  slug: viberate-airplay-track-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Apple Music API from Viberate — 6 operation(s) for apple music.
  name: Viberate Apple Music API
  phrasing_intents:
  - id: getArtistByUuidApplePlaylists
    intent: List Apple playlists featuring an artist
    question: Which Apple playlists include an artist's tracks?
  - id: getArtistByUuidApplePlaylistedTracks
    intent: List tracks of an artist featured on Apple playlists
    question: What songs by an artist are on Apple playlists?
  - id: getArtistByUuidAppleActivePlaylistsHistorical
    intent: Track an artist's Apple playlists over time
    question: How many Apple playlists has an artist been on each week?
  - id: getArtistByUuidApplePlaylistAddsHistorical
    intent: Track weekly adds of an artist to Apple playlists
    question: How many times has an artist been added to Apple playlists each week?
  - id: getArtistByUuidApplePlaylistDropsHistorical
    intent: Track weekly drops of an artist from Apple playlists
    question: How many times has an artist been dropped from Apple playlists each week?
  - id: getArtistByUuidAppleTracksOnPlaylistsHistorical
    intent: Track weekly tracks-on-playlists for an artist
    question: How many of an artist's tracks are on Apple playlists each week?
  phrasing_ops: 6
  slug: viberate-apple-music-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Apple Track API from Viberate — 2 operation(s) for apple track.
  name: Viberate Apple Track API
  phrasing_intents:
  - id: getTrackByUuidAppleActivePlaylistsHistorical
    intent: Get a track's Apple active playlists over time
    question: How many Apple playlists has a track been in each week?
  - id: getTrackByUuidApplePlaylists
    intent: List Apple playlists featuring a track
    question: Which Apple playlists include a particular track?
  phrasing_ops: 2
  slug: viberate-apple-track-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Beatport API from Viberate — 2 operation(s) for beatport.
  name: Viberate Beatport API
  phrasing_intents:
  - id: getArtistByUuidBeatportTracks
    intent: List an artist's tracks on Beatport
    question: Which tracks by an artist are available on Beatport?
  - id: getArtistByUuidBeatportPerformancePointsHistorical
    intent: Get an artist's Beatport performance points over time
    question: How many Beatport performance points has an artist earned each month?
  phrasing_ops: 2
  slug: viberate-beatport-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Deezer API from Viberate — 1 operation(s) for deezer.
  name: Viberate Deezer API
  phrasing_intents:
  - id: getArtistByUuidDeezerFanbaseHistorical
    intent: Get an artist's historical Deezer fanbase
    question: How has an artist's total Deezer follower count changed over time?
  phrasing_ops: 1
  slug: viberate-deezer-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Facebook API from Viberate — 1 operation(s) for facebook.
  name: Viberate Facebook API
  phrasing_intents:
  - id: getArtistByUuidFacebookFanbaseHistorical
    intent: Get an artist's weekly Facebook fans
    question: How many Facebook followers did an artist have each week?
  phrasing_ops: 1
  slug: viberate-facebook-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The General API from Viberate — 6 operation(s) for general.
  name: Viberate General API
  phrasing_intents:
  - id: getArtistSearch
    intent: Search artists by name
    question: How do I find an artist by their name?
  - id: getArtistAdvancedSearch
    intent: Advanced artist search
    question: Can I run an advanced artist search with more filters?
  - id: getArtistByChannelByChannelNameByLinkID
    intent: Find an artist by channel ID
    question: How do I find an artist when I only have their Instagram ID?
  - id: getArtistByUuidDetails
    intent: Get an artist's detailed profile
    question: Where can I see an artist's detailed profile?
  - id: getArtistByUuidLinks
    intent: Get an artist's channel links
    question: Which social media links are attached to an artist?
  - id: getArtistByUuidPdf
    intent: Export an artist's profile as a PDF
    question: Can I generate a PDF of an artist's profile?
  phrasing_ops: 6
  slug: viberate-general-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The General Apple Playlist API from Viberate — 3 operation(s) for general apple playlist.
  name: Viberate General Apple Playlist API
  phrasing_intents:
  - id: getPlaylistAppleSearch
    intent: Search Apple playlists by title
    question: How do I find an Apple playlist by its title?
  - id: getPlaylistAppleByChannelAppleByLinkID
    intent: Find Apple playlists by Apple ID
    question: How do I find the Apple playlist for a given Apple ID?
  - id: getPlaylistAppleByUuidDetails
    intent: Get details of an Apple playlist
    question: How do I get detailed information about an Apple playlist?
  phrasing_ops: 3
  slug: viberate-general-apple-playlist-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The General City API from Viberate — 2 operation(s) for general city.
  name: Viberate General City API
  phrasing_intents:
  - id: getCityByIdDetails
    intent: Get a city's details
    question: What are the details of a city by its slug?
  - id: getCitySearch
    intent: Search cities by name
    question: How do I find a city by its name?
  phrasing_ops: 2
  slug: viberate-general-city-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The General Event API from Viberate — 4 operation(s) for general event.
  name: Viberate General Event API
  phrasing_intents:
  - id: getEventByUuidDetails
    intent: Get an event's details
    question: What details are available for a specific event?
  - id: getEventByUuidLineup
    intent: Get an event's lineup
    question: Who is playing at a particular event?
  - id: getEventSearch
    intent: Search events by name
    question: How do I find events by name?
  - id: getEventByChannelByChannelNameByLinkID
    intent: Find an event by channel ID
    question: How do I find an event using its channel ID?
  phrasing_ops: 4
  slug: viberate-general-event-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The General Festival API from Viberate — 9 operation(s) for general festival.
  name: Viberate General Festival API
  phrasing_intents:
  - id: getFestivalByUuidDetails
    intent: Get a festival's details
    question: What are the details of a music festival?
  - id: getFestivalByUuidLinks
    intent: Get a festival's channel links
    question: Where can I find a festival's social media links?
  - id: getFestivalByUuidLineup
    intent: Get a festival's lineup
    question: Who is playing at a music festival?
  - id: getFestivalSearch
    intent: Search festivals by name
    question: Which music festivals are named Coachella?
  - id: getFestivalByChannelByChannelNameByLinkID
    intent: Find a festival by channel ID
    question: How do I find a festival by its Instagram handle?
  - id: getFestivalByUuidEditions
    intent: List a festival's editions
    question: What past editions has a festival had?
  - id: getFestivalByUuidImages
    intent: Get a festival's images
    question: Where can I get photos of a music festival?
  - id: getFestivalByUuidHighlights
    intent: Get a festival's highlights
    question: What are the highlights of a music festival?
  phrasing_ops: 9
  slug: viberate-general-festival-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The General Label API from Viberate — 4 operation(s) for general label.
  name: Viberate General Label API
  phrasing_intents:
  - id: getLabelByUuidDetails
    intent: Get a label's details
    question: What are the details of a record label by its UUID?
  - id: getLabelByUuidLinks
    intent: Get a label's channel links
    question: Where can I find a label's social or music links?
  - id: getLabelSearch
    intent: Search labels by title
    question: How do I find a record label by its name?
  - id: getLabelByChannelByChannelNameByLinkID
    intent: Find a label by channel ID
    question: Can I find a label using its channel ID?
  phrasing_ops: 4
  slug: viberate-general-label-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The General Playlist API from Viberate — 7 operation(s) for general playlist.
  name: Viberate General Playlist API
  phrasing_intents:
  - id: getPlaylistByUuidSpotifyLabelDistribution
    intent: Get a playlist's label distribution
    question: Which record labels are most represented on a playlist?
  - id: getPlaylistSearch
    intent: Search playlists by title
    question: How do I find playlists by their title?
  - id: getPlaylistByUuidSpotifyPotentialAudience
    intent: Get a playlist's potential audience
    question: How many listeners could a playlist reach?
  - id: getPlaylistByChannelByChannelNameByLinkID
    intent: Find a playlist by Spotify ID and channel
    question: How do I find a playlist by its Spotify ID?
  - id: getPlaylistByUuidSpotifyFollowersHistorical
    intent: Get a playlist's follower history
    question: How has a playlist's follower count changed over time?
  - id: getPlaylistByUuidDetails
    intent: Get a playlist's details
    question: What are the details of a playlist?
  - id: getPlaylistByUuidTracks
    intent: Get a playlist's tracks
    question: How do I list the tracks on a playlist?
  phrasing_ops: 7
  slug: viberate-general-playlist-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The General Track API from Viberate — 5 operation(s) for general track.
  name: Viberate General Track API
  phrasing_intents:
  - id: getTrackSearch
    intent: Search tracks by title
    question: How do I find a track by its title?
  - id: getTrackByChannelByChannelNameByLinkID
    intent: Get a track by channel ID
    question: How do I look up a track using its ID on a music service?
  - id: getTrackByIsrcByIsrc
    intent: Get a track by ISRC
    question: How do I find a track using its ISRC?
  - id: getTrackByUuidDetails
    intent: Get a track's details
    question: How do I get detailed information about a track?
  - id: getTrackByUuidLinks
    intent: Get a track's channel links
    question: Where can I find the links to a track on music services?
  phrasing_ops: 5
  slug: viberate-general-track-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The General Venue API from Viberate — 8 operation(s) for general venue.
  name: Viberate General Venue API
  phrasing_intents:
  - id: getVenueByUuidDetails
    intent: Get a venue's details
    question: What are the details of a venue by its UUID?
  - id: getVenueByUuidLinks
    intent: Get a venue's social links
    question: Where can I find a venue's social media links?
  - id: getVenueByUuidImages
    intent: Get a venue's images
    question: What photos are available for a venue?
  - id: getVenueByUuidHighlights
    intent: Get a venue's highlights
    question: What are the highlights of a venue?
  - id: getVenueByUuidUpcomingEvents
    intent: List a venue's upcoming events
    question: What events are coming up at a venue?
  - id: getVenueByUuidPastEvents
    intent: List a venue's past events
    question: Which events have happened at a venue?
  - id: getVenueSearch
    intent: Search venues by name
    question: How do I find a venue by its name?
  - id: getVenueByChannelByChannelNameByLinkID
    intent: Find a venue by its channel ID
    question: Can I find a venue by its Instagram or TikTok ID?
  phrasing_ops: 8
  slug: viberate-general-venue-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Instagram API from Viberate — 6 operation(s) for instagram.
  name: Viberate Instagram API
  phrasing_intents:
  - id: getArtistByUuidInstagramAudience
    intent: Break down an artist's Instagram audience
    question: How many of an artist's Instagram followers are in each country and age group?
  - id: getArtistByUuidInstagramFanbaseHistorical
    intent: Get an artist's Instagram followers weekly
    question: How has an artist's total Instagram following changed week by week?
  - id: getArtistByUuidInstagramFanbaseHistoricalDaily
    intent: Get an artist's Instagram followers daily
    question: Can I see an artist's Instagram follower count day by day?
  - id: getArtistByUuidInstagramLikesHistorical
    intent: Get an artist's Instagram likes weekly
    question: How have an artist's Instagram likes changed each week?
  - id: getArtistByUuidInstagramLikesHistoricalDaily
    intent: Get an artist's Instagram likes daily
    question: Can I see an artist's Instagram likes day by day?
  - id: getArtistByUuidInstagramTopPosts
    intent: Get an artist's top Instagram posts
    question: Which Instagram posts of an artist got the most likes in the last 3 and 12 months?
  phrasing_ops: 6
  slug: viberate-instagram-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Instagram Festival API from Viberate — 2 operation(s) for instagram festival.
  name: Viberate Instagram Festival API
  phrasing_intents:
  - id: getFestivalByUuidInstagramTopPosts
    intent: Get a festival's top Instagram posts
    question: What are the top Instagram posts for an upcoming music festival?
  - id: getFestivalByUuidInstagramLineupAudience
    intent: Break down a festival's lineup audience
    question: How many Instagram followers does each artist on a festival lineup have?
  phrasing_ops: 2
  slug: viberate-instagram-festival-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Shazam API from Viberate — 2 operation(s) for shazam.
  name: Viberate Shazam API
  phrasing_intents:
  - id: getArtistByUuidShazamShazamsHistorical
    intent: Get an artist's Shazam history
    question: How has an artist's Shazam count changed week by week?
  - id: getArtistByUuidShazamTracks
    intent: List an artist's tracks on Shazam
    question: Which of an artist's tracks are trending on Shazam?
  phrasing_ops: 2
  slug: viberate-shazam-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Shazam Track API from Viberate — 1 operation(s) for shazam track.
  name: Viberate Shazam Track API
  phrasing_intents:
  - id: getTrackByUuidShazamShazamsHistorical
    intent: Get a track's Shazams per week
    question: How many times has a track been Shazamed each week?
  phrasing_ops: 1
  slug: viberate-shazam-track-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Social Media API from Viberate — 1 operation(s) for social media.
  name: Viberate Social Media API
  phrasing_intents:
  - id: getArtistByUuidSocialPerformancePointsHistorical
    intent: Get an artist's social media performance points
    question: How many social media performance points did an artist earn each month?
  phrasing_ops: 1
  slug: viberate-social-media-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Soundcloud API from Viberate — 5 operation(s) for soundcloud.
  name: Viberate Soundcloud API
  phrasing_intents:
  - id: getArtistByUuidSoundcloudFanbaseHistorical
    intent: Get SoundCloud followers per week
    question: How many SoundCloud followers did an artist have each week?
  - id: getArtistByUuidSoundcloudFanbaseHistoricalDaily
    intent: Get SoundCloud followers daily
    question: How did an artist's SoundCloud followers change each day?
  - id: getArtistByUuidSoundcloudPlaysHistorical
    intent: Get SoundCloud plays per week
    question: How many SoundCloud plays did an artist get each week?
  - id: getArtistByUuidSoundcloudPlaysHistoricalDaily
    intent: Get SoundCloud plays daily
    question: How did an artist's SoundCloud plays change each day?
  - id: getArtistByUuidSoundcloudTracks
    intent: List an artist's SoundCloud tracks
    question: Which tracks of an artist are on SoundCloud?
  phrasing_ops: 5
  slug: viberate-soundcloud-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Soundcloud Track API from Viberate — 2 operation(s) for soundcloud track.
  name: Viberate Soundcloud Track API
  phrasing_intents:
  - id: getTrackByUuidSoundcloudPlaysHistorical
    intent: Get a track's SoundCloud plays per week
    question: How many SoundCloud plays did a track get each week?
  - id: getTrackByUuidSoundcloudLikesHistorical
    intent: Get a track's SoundCloud likes per week
    question: How many SoundCloud likes did a track get each week?
  phrasing_ops: 2
  slug: viberate-soundcloud-track-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Spotify Festival API from Viberate — 1 operation(s) for spotify festival.
  name: Viberate Spotify Festival API
  phrasing_intents:
  - id: getFestivalByUuidSpotifyLineupStreaming
    intent: Get a festival's lineup monthly streams
    question: How many monthly streams does each artist on a festival's lineup have?
  phrasing_ops: 1
  slug: viberate-spotify-festival-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Spotify Label API from Viberate — 2 operation(s) for spotify label.
  name: Viberate Spotify Label API
  phrasing_intents:
  - id: getLabelByUuidSpotifyCountries
    intent: Get a label's Spotify audience
    question: How many listeners does a label have on Spotify?
  - id: getLabelByUuidSpotifyStreamsHistorical
    intent: Get a label's historical Spotify streams
    question: How have a label's Spotify streams trended over time?
  phrasing_ops: 2
  slug: viberate-spotify-label-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Spotify Track API from Viberate — 5 operation(s) for spotify track.
  name: Viberate Spotify Track API
  phrasing_intents:
  - id: getTrackByUuidSpotifyStreamsHistorical
    intent: Get a track's weekly Spotify streams
    question: How many weekly Spotify streams did a track get in a date range?
  - id: getTrackByUuidSpotifyPlaylistsReachHistorical
    intent: Get a track's weekly playlist reach
    question: How many playlist followers heard a track each week?
  - id: getTrackByUuidSpotifyActivePlaylistsHistorical
    intent: Get a track's weekly active playlists
    question: How many active Spotify playlists featured a track each week?
  - id: getTrackByUuidSpotifyPopularityHistorical
    intent: Get a track's weekly Spotify popularity
    question: What is a track's Spotify popularity index each week?
  - id: getTrackByUuidSpotifyPlaylists
    intent: List playlists featuring a track
    question: Which Spotify playlists feature a particular track?
  phrasing_ops: 5
  slug: viberate-spotify-track-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The tiktok API from Viberate — 7 operation(s) for tiktok.
  name: Viberate Tiktok API
  phrasing_intents:
  - id: getArtistByUuidTiktokAudience
    intent: Break down an artist's TikTok followers by country and age
    question: How many of an artist's TikTok followers are in each country?
  - id: getArtistByUuidTiktokFanbaseHistorical
    intent: Get an artist's TikTok followers over time
    question: How has an artist's total TikTok follower count changed over time?
  - id: getArtistByUuidTiktokFanbaseHistoricalDaily
    intent: Get an artist's daily TikTok follower changes
    question: What was the daily change in an artist's TikTok followers?
  - id: getArtistByUuidTiktokLikesHistorical
    intent: Get an artist's weekly TikTok likes over time
    question: How have an artist's TikTok likes changed each week?
  - id: getArtistByUuidTiktokLikesHistoricalDaily
    intent: Get an artist's daily TikTok likes
    question: What was the daily change in an artist's TikTok likes?
  - id: getArtistByUuidTiktokViewsHistoricalDaily
    intent: Get an artist's daily TikTok views
    question: What was the daily change in an artist's TikTok views?
  - id: getArtistByUuidTiktokTopPosts
    intent: List an artist's top TikTok posts
    question: Which of an artist's TikTok videos are the most popular?
  phrasing_ops: 7
  slug: viberate-tiktok-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The TikTok Festival API from Viberate — 1 operation(s) for tiktok festival.
  name: Viberate TikTok Festival API
  phrasing_intents:
  - id: getFestivalByUuidTiktokLineupAudience
    intent: Get TikTok audience breakdown for a festival lineup
    question: How many TikTok followers does each artist on a festival lineup have by country and age?
  phrasing_ops: 1
  slug: viberate-tiktok-festival-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The TikTok Track API from Viberate — 3 operation(s) for tiktok track.
  name: Viberate TikTok Track API
  phrasing_intents:
  - id: getTrackByUuidTiktokPostsHistorical
    intent: Get a track's TikTok posts per week
    question: How many TikTok posts has a track been used in each week?
  - id: getTrackByUuidTiktokLikesHistorical
    intent: Get a track's TikTok likes per week
    question: How many TikTok likes has a track received per week?
  - id: getTrackByUuidTiktokViewsHistorical
    intent: Get a track's TikTok views per week
    question: How many TikTok views has a track gotten per week?
  phrasing_ops: 3
  slug: viberate-tiktok-track-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Trending Track API from Viberate — 2 operation(s) for trending track.
  name: Viberate Trending Track API
  phrasing_intents:
  - id: getTrackTrendingSpotifyCountry
    intent: Get trending Spotify tracks by country
    question: What are the most trending Spotify tracks in a given country?
  - id: getTrackTrendingYoutubeCountry
    intent: Get trending YouTube tracks by country
    question: What are the most trending YouTube tracks in a given country?
  phrasing_ops: 2
  slug: viberate-trending-track-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Viberate API from Viberate — 12 operation(s) for viberate.
  name: Viberate Viberate API
  phrasing_intents:
  - id: getArtistViberateChart
    intent: Rank artists by music and social performance
    question: Which artists rank highest across music and social media performance?
  - id: getArtistByUuidViberateEvents
    intent: List an artist's upcoming and past events
    question: What concerts and festivals are coming up for an artist?
  - id: getArtistByUuidViberateFanbaseDistribution
    intent: Break down an artist's fanbase by channel
    question: How many followers, fans and subscribers does an artist have on each channel?
  - id: getArtistByUuidViberateRanks
    intent: Get an artist's current and previous month's rank
    question: What is an artist's current Viberate rank?
  - id: getArtistByUuidViberateTracks
    intent: List an artist's available tracks
    question: Which songs are available for an artist?
  - id: getArtistByUuidViberateSimilarArtists
    intent: Find artists similar to a given artist
    question: Which artists are similar to a given artist?
  - id: getArtistByUuidViberateChartTopPositions
    intent: Get an artist's top chart positions
    question: What are an artist's highest chart positions?
  - id: getArtistByUuidViberatePerformancePointsHistorical
    intent: Get an artist's performance points over time
    question: How have an artist's performance points trended month by month?
  phrasing_ops: 12
  slug: viberate-viberate-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Viberate Apple Playlist API from Viberate — 1 operation(s) for viberate apple playlist.
  name: Viberate Viberate Apple Playlist API
  phrasing_intents:
  - id: getPlaylistAppleViberateChart
    intent: Get the Viberate Apple Playlist Chart
    question: Which songs are trending on Apple playlists right now?
  phrasing_ops: 1
  slug: viberate-viberate-apple-playlist-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Viberate City API from Viberate — 9 operation(s) for viberate city.
  name: Viberate Viberate City API
  phrasing_intents:
  - id: getCityByIdViberateTopArtistsByMonthlyListeners
    intent: Get a city's top artists by Spotify listeners
    question: Which artists in a city have the most Spotify monthly listeners?
  - id: getCityByIdViberateTopArtistsByViews
    intent: Get a city's top artists by YouTube views
    question: What artists in a city get the most YouTube views?
  - id: getCityByIdViberateTopArtistsByFollowers
    intent: Get a city's top artists by Instagram followers
    question: Which artists in a city have the most Instagram followers?
  - id: getCityByIdViberateTopFestivalsByLineup
    intent: Get a city's top festivals by lineup strength
    question: Which festivals in a city have the strongest lineups?
  - id: getCityByIdViberateTopSubgenres
    intent: Get a city's top subgenres
    question: What are the most popular music subgenres in a city?
  - id: getCityByIdViberateCompareArtists
    intent: Compare artists' city data
    question: How do several artists compare in listeners and views within a city?
  - id: getCityByIdViberateVenues
    intent: List a city's venues ranked by venue rank
    question: Which venues are ranked highest in a city?
  - id: getCityByIdViberateUpcomingEvents
    intent: List a city's upcoming events
    question: What concerts and events are coming up in a city?
  phrasing_ops: 9
  slug: viberate-viberate-city-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Viberate Entity IDs API from Viberate — 4 operation(s) for viberate entity ids.
  name: Viberate Viberate Entity IDs API
  phrasing_intents:
  - id: getChannelList
    intent: List music channels and IDs
    question: Which channel IDs can I use to look up music channels?
  - id: getSubgenreList
    intent: List music subgenres and IDs
    question: Which subgenre IDs can I use to look up music subgenres?
  - id: getHighlightList
    intent: List music highlights and IDs
    question: Which highlight IDs can I use to look up music highlights?
  - id: getAmenityList
    intent: List venue amenities and IDs
    question: Which amenity IDs can I use to look up venue amenities?
  phrasing_ops: 4
  slug: viberate-viberate-entity-ids-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Viberate Festival API from Viberate — 4 operation(s) for viberate festival.
  name: Viberate Viberate Festival API
  phrasing_intents:
  - id: getFestivalByUuidLineupAudience
    intent: Get a festival's audience stats
    question: How many people attended a festival's lineup in Viberate?
  - id: getFestivalByUuidLineupStreaming
    intent: Get a festival's lineup streaming data
    question: How much have the artists on a festival's lineup been streamed?
  - id: getFestivalByUuidViberateRanks
    intent: Get a festival's Viberate ranks
    question: What is a festival's current and previous month's Viberate rank?
  - id: getFestivalViberateChart
    intent: Browse the Viberate Festival Chart
    question: Which festivals are on the Viberate Festival Chart?
  phrasing_ops: 4
  slug: viberate-viberate-festival-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Viberate Label API from Viberate — 3 operation(s) for viberate label.
  name: Viberate Viberate Label API
  phrasing_intents:
  - id: getLabelByUuidViberateTracks
    intent: Get a label's track stats
    question: How many tracks has a label released in a given timeframe?
  - id: getLabelByUuidViberateArtists
    intent: Get a label's artist stats
    question: Which artists on a label have the most streams?
  - id: getLabelViberateChart
    intent: Get the label chart
    question: Which labels are trending most on Viberate?
  phrasing_ops: 3
  slug: viberate-viberate-label-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Viberate Playlist API from Viberate — 1 operation(s) for viberate playlist.
  name: Viberate Viberate Playlist API
  phrasing_intents:
  - id: getPlaylistViberateChart
    intent: Rank playlists by reach
    question: Which playlists have the most reach on Viberate?
  phrasing_ops: 1
  slug: viberate-viberate-playlist-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Viberate Track API from Viberate — 4 operation(s) for viberate track.
  name: Viberate Viberate Track API
  phrasing_intents:
  - id: getTrackViberateChart
    intent: Rank tracks by Viberate performance
    question: Which tracks rank highest on the Viberate chart?
  - id: getTrackByUuidViberateRanks
    intent: Get a track's current and historical ranks
    question: What is a track's current Viberate rank?
  - id: getTrackByUuidViberateStatsAlltime
    intent: Get a track's all-time stats across channels
    question: What are a track's all-time stats across every channel?
  - id: getTrackByUuidViberateStats
    intent: Get a track's Viberate stats over time
    question: How has a track's popularity changed day by day?
  phrasing_ops: 4
  slug: viberate-viberate-track-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Viberate Venue API from Viberate — 1 operation(s) for viberate venue.
  name: Viberate Viberate Venue API
  phrasing_intents:
  - id: getVenueViberateChart
    intent: Get the Viberate Venue Chart
    question: Which venues are trending on Viberate right now?
  phrasing_ops: 1
  slug: viberate-viberate-venue-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Youtube API from Viberate — 6 operation(s) for youtube.
  name: Viberate YouTube API
  phrasing_intents:
  - id: getArtistByUuidYoutubeAudience
    intent: Break down a YouTube fanbase by country and age
    question: How many of an artist's YouTube followers are in each country and age group?
  - id: getArtistByUuidYoutubeFanbaseHistorical
    intent: Get weekly YouTube follower totals over a date range
    question: How has an artist's total YouTube follower count changed week by week?
  - id: getArtistByUuidYoutubeFanbaseHistoricalDaily
    intent: Get daily YouTube follower counts and changes
    question: What were an artist's daily YouTube follower counts and changes over a date range?
  - id: getArtistByUuidYoutubeViewsHistorical
    intent: Get weekly YouTube views over a date range
    question: How many YouTube views has an artist had each week?
  - id: getArtistByUuidYoutubeVideos
    intent: List an artist's YouTube videos
    question: Which YouTube videos has an artist uploaded?
  - id: getArtistByUuidYoutubeViewsByLocation
    intent: Get monthly YouTube views by city and country
    question: Which cities and countries are an artist's YouTube views strongest in?
  phrasing_ops: 6
  slug: viberate-youtube-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Youtube Festival API from Viberate — 2 operation(s) for youtube festival.
  name: Viberate Youtube Festival API
  phrasing_intents:
  - id: getFestivalByUuidYoutubeLineupAudience
    intent: Get a festival's lineup YouTube audience by country
    question: How many YouTube followers does a festival's lineup have in each country?
  - id: getFestivalByUuidYoutubeLineupStreaming
    intent: Get a festival's lineup YouTube monthly streams
    question: How many monthly YouTube streams does a festival's lineup get?
  phrasing_ops: 2
  slug: viberate-youtube-festival-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Youtube Track API from Viberate — 4 operation(s) for youtube track.
  name: Viberate Youtube Track API
  phrasing_intents:
  - id: getTrackByUuidYoutubeViewsByCountry
    intent: Get a track's YouTube views by country
    question: How many views has a track gotten in each country on YouTube?
  - id: getTrackByUuidYoutubeViewsHistorical
    intent: Get a track's YouTube views over time
    question: How have a track's YouTube views trended week by week?
  - id: getTrackByUuidYoutubeLikesHistorical
    intent: Get a track's YouTube likes over time
    question: How have a track's YouTube likes changed over time?
  - id: getTrackByUuidYoutubeCommentsHistorical
    intent: Get a track's YouTube comments over time
    question: How have a track's YouTube comments trended week by week?
  phrasing_ops: 4
  slug: viberate-youtube-track-api
- baseURL: https://data.viberate.com/api/v1
  baseurl_source: declared
  description: The Spotify API from Viberate — 16 operation(s) for spotify.
  name: Viberate Spotify API
  phrasing_intents:
  - id: getArtistByUuidSpotifyFanbaseHistorical
    intent: Get an artist's weekly Spotify followers
    question: How many Spotify followers did an artist have each week?
  - id: getArtistByUuidSpotifyFanbaseHistoricalDaily
    intent: Get an artist's daily Spotify followers
    question: How did an artist's Spotify followers change day by day?
  - id: getArtistByUuidSpotifyStreamsHistorical
    intent: Get an artist's weekly Spotify streams
    question: How many Spotify streams did an artist get each week?
  - id: getArtistByUuidSpotifyPopularityHistorical
    intent: Get an artist's monthly Spotify popularity index
    question: What is an artist's Spotify popularity index each month?
  - id: getArtistByUuidSpotifyListenersHistorical
    intent: Get an artist's weekly Spotify listeners
    question: How many Spotify listeners does an artist have each week?
  - id: getArtistByUuidSpotifyListenersHistoricalDaily
    intent: Get an artist's daily Spotify listeners
    question: How did an artist's Spotify listeners change day by day?
  - id: getArtistByUuidSpotifyPlaylistReachHistorical
    intent: Get an artist's playlist reach
    question: How many followers of playlists featuring an artist's tracks?
  - id: getArtistByUuidSpotifyActivePlaylistsHistorical
    intent: Get an artist's weekly active playlists
    question: How many active playlists feature an artist each week?
  phrasing_ops: 16
  slug: viberate-spotify-api
artifact_total: 61
common:
- group: commercial
  href: https://artifacts.apis.io/viberate/plans/viberate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viberate-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/viberate/rules/viberate-rules.yml
  title: ''
  type: Spectral
  url: rules/viberate-rules.yml
- group: design
  href: https://artifacts.apis.io/viberate/json-ld/viberate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/viberate-context.jsonld
- group: design
  href: https://artifacts.apis.io/viberate/vocabulary/viberate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/viberate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/viberate/data-model/viberate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viberate-data-model.yml
- group: design
  href: https://artifacts.apis.io/viberate/conformance/viberate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viberate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/viberate/llms/viberate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viberate-llms.txt
- group: agent
  href: https://artifacts.apis.io/viberate/mcp/viberate-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/viberate-mcp.yml
- group: other
  href: https://artifacts.apis.io/viberate/hosts/viberate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viberate-hosts.yml
- group: other
  href: https://artifacts.apis.io/viberate/vendors/viberate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viberate-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viberate.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://www.viberate.com/help/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.viberate.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viberate.com/privacy-and-cookie-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.viberate.com/blog/
- group: auth
  href: https://artifacts.apis.io/viberate/authentication/viberate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/viberate-authentication.yml
- group: auth
  href: https://artifacts.apis.io/viberate/security/viberate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viberate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viberate.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.viberate.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.viberate.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.viberate.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.viberate.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.viberate.com/signup/
- group: start
  title: ''
  type: Login
  url: https://app.viberate.com/login/
- group: commercial
  href: https://artifacts.apis.io/viberate/terms/viberate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/viberate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/viberate/privacy/viberate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/viberate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/viberate/eligibility/viberate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/viberate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/viberate/ai-preferences/viberate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/viberate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/viberate/data-license/viberate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/viberate-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://viberate.com/
  reason: no-developer-program
  state: none
created: '2026-10-12'
description: Viberate provides music analytics and data services, offering insights across platforms such as Spotify, TikTok, Apple Music, YouTube, and radio. Their platform delivers artist, song, playlist, audience, and festival analytics, along with industry trends and market intelligence, enabling A&R teams, event organizers, and artists to make data‑driven decisions.
finops:
- has_sources: true
  method: derived
  name: Viberate Finops
  primary_unit: subscription
  service_category: ''
  slug: viberate-finops
  template: false
image: https://viberate.ams3.cdn.digitaloceanspaces.com/com/analytics-share.jpg
json_schemas:
- name: GetArtistAdvancedSearchResponse
  property_count: 7
  slug: viberate-get-artist-advanced-search-response
- name: GetArtistByChannelChannelnameLinkidResponse
  property_count: 13
  slug: viberate-get-artist-by-channel-channelname-linkid-response
- name: GetArtistSearchResponse
  property_count: 15
  slug: viberate-get-artist-search-response
- name: GetArtistViberateChartResponse
  property_count: 3
  slug: viberate-get-artist-viberate-chart-response
- name: GetRateLimitStatusResponse
  property_count: 5
  slug: viberate-get-rate-limit-status-response
- name: GetShareDocsLogoPngResponse
  property_count: 2
  slug: viberate-get-share-docs-logo-png-response
jsonld:
- class_count: 6
  name: Viberate Context
  property_count: 18
  slug: viberate-context
layout: provider
mcp_servers:
- description: Remote MCP server at api-docs.viberate.com.
  name: Viberate MCP Server
  slug: viberate-mcp-yml
modified: '2026-10-12'
name: Viberate
nav: Providers
network: true
overview: 'Viberate is listed with 47 APIs on the [APIs.io](https://apis.io/) network, including Artist API, Rate Limit API, Share API, and 44 more. Tagged areas include Music, Analytics, Data, and Platform.


  The Viberate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Viberate''s developer surface includes support, engineering blog, authentication, documentation, API reference, pricing, signup flow, and 22 more developer resources.'
plans:
- name: Viberate Plans Pricing
  plan_count: 3
  slug: viberate-plans-pricing
- name: Viberate Price Estimates
  plan_count: 0
  slug: viberate-price-estimates
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Viberate API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: viberate-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 51.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.48
  coverage:
    artifact_dirs: 31
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 27.9
    discoverability: 71.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 8.5
      total: 47
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/viberate/viberate-2026-11-03T145810.png
security:
- kind: authentication
  name: Viberate Authentication
  slug: viberate-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Viberate Domain Security
  slug: viberate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viberate
tags:
- Music
- Analytics
- Data
- Platform
website: https://viberate.com/
---
