---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SocialAPIs Agentic Access
  operation_count: 53
  slug: socialapis-agentic-access
  summary_line: 53 operations
api_count: 1
apis:
- baseURL: https://api.socialapis.io
  baseurl_source: declared
  description: Your plan, usage and limits. These calls are free.
  name: SocialAPIs Account API
  phrasing_intents:
  - id: account_get_usage
    intent: Check my plan and credits
    question: How many credits do I have left on my plan?
  - id: account_get_top_ups
    intent: View my credit top-up history
    question: When did I last buy more credits?
  - id: account_get_limits
    intent: View my plan's rate limits
    question: What are my rate limits on the current plan?
  phrasing_ops: 3
  slug: socialapis-account-api
- baseURL: https://api.socialapis.io
  baseurl_source: declared
  description: 'Public Facebook groups: details, ID, posts and videos.'
  name: SocialAPIs Facebook Groups API
  phrasing_intents:
  - id: facebook_get_group_id
    intent: Resolve a Facebook group link to its ID
    question: How do I turn a public Facebook group URL into its numeric group ID?
  - id: facebook_get_group_details
    intent: Get a Facebook group's metadata and stats
    question: What is the member count, privacy and activity of a public Facebook group?
  - id: facebook_get_group_posts
    intent: List recent posts from a Facebook group
    question: What are the latest posts in a public Facebook group?
  - id: facebook_get_group_videos
    intent: List videos posted in a Facebook group
    question: Which videos have been posted in a public Facebook group?
  - id: facebook_get_group_albums
    intent: List a Facebook group's photo albums
    question: Which photo albums does a public Facebook group have?
  phrasing_ops: 5
  slug: socialapis-facebook-groups-api
- baseURL: https://api.socialapis.io
  baseurl_source: declared
  description: Marketplace listings, vehicles, rentals, sellers and categories.
  name: SocialAPIs Facebook Marketplace API
  phrasing_intents:
  - id: facebook_marketplace_search
    intent: Search items for sale on Facebook Marketplace
    question: How do I find used furniture for sale near a city on Facebook Marketplace?
  - id: facebook_marketplace_listing
    intent: Get a Marketplace listing
    question: What does a specific Marketplace listing say about the item and seller?
  - id: facebook_marketplace_seller
    intent: Get a Marketplace seller's profile
    question: What rating and reviews does a Marketplace seller have?
  - id: facebook_marketplace_categories
    intent: List Marketplace categories
    question: What category URLs can I use to filter Marketplace searches?
  - id: facebook_marketplace_city_coordinates
    intent: Get GPS coordinates for a city
    question: What latitude and longitude should I use for a city in Marketplace searches?
  - id: facebook_marketplace_vehicles
    intent: Search Marketplace vehicles
    question: How do I find cars for sale on Facebook Marketplace near a location?
  - id: facebook_marketplace_rentals
    intent: Search Marketplace rental listings
    question: How do I find apartments or rooms to rent on Facebook Marketplace?
  phrasing_ops: 7
  slug: socialapis-facebook-marketplace-api
- baseURL: https://api.socialapis.io
  baseurl_source: declared
  description: Download Facebook images and videos.
  name: SocialAPIs Facebook Media API
  phrasing_intents:
  - id: facebook_download_media
    intent: Get downloadable URLs for Facebook media
    question: How do I get a direct download link for an image or video from a Facebook post?
  phrasing_ops: 1
  slug: socialapis-facebook-media-api
- baseURL: https://api.socialapis.io
  baseurl_source: declared
  description: 'Public Facebook pages: details, ID, posts, videos and reels.'
  name: SocialAPIs Facebook Pages API
  phrasing_intents:
  - id: facebook_get_page_id
    intent: Get a Facebook page ID from its URL
    question: How do I turn a Facebook page URL into its numeric page ID?
  - id: facebook_get_page_details
    intent: Get a Facebook page's profile details
    question: What are a Facebook page's name, category, follower count and contact info?
  - id: facebook_get_page_posts
    intent: List a Facebook page's recent posts
    question: What posts has a Facebook page published recently?
  - id: facebook_get_page_reels
    intent: List a Facebook page's reels
    question: Which short-form reels has a Facebook page posted?
  - id: facebook_get_page_videos
    intent: List a Facebook page's uploaded videos
    question: What videos has a Facebook page uploaded?
  - id: facebook_get_page_albums
    intent: List a Facebook page's photo albums
    question: What photo albums does a Facebook page have?
  phrasing_ops: 6
  slug: socialapis-facebook-pages-api
- baseURL: https://api.socialapis.io
  baseurl_source: declared
  description: 'Facebook posts and videos: details, attachments, comments and replies.'
  name: SocialAPIs Facebook Posts API
  phrasing_intents:
  - id: facebook_get_post_id
    intent: Extract a Facebook post ID from a link
    question: How do I get the numeric post ID from a Facebook post URL?
  - id: facebook_get_post_details
    intent: Get basic details of a Facebook post
    question: What text, author and timestamp does a Facebook post have?
  - id: facebook_get_post_details_extended
    intent: Get extended details of a Facebook post
    question: How many views does a reel or video post have?
  - id: facebook_get_post_attachments
    intent: List media attachments on a Facebook post
    question: Which images and videos are attached to a Facebook post?
  - id: facebook_get_video_details
    intent: Get metadata for a Facebook video post
    question: What title, hashtags and owner does a Facebook video post have?
  - id: facebook_get_post_comments
    intent: List top-level comments on a Facebook post
    question: What are the top-level comments on a Facebook post or reel?
  - id: facebook_get_comment_replies
    intent: Fetch replies to a Facebook comment
    question: How do I read the replies to a specific comment on a Facebook post?
  phrasing_ops: 7
  slug: socialapis-facebook-posts-api
- baseURL: https://api.socialapis.io
  baseurl_source: declared
  description: Keyword search for Facebook pages, people, posts, videos and locations.
  name: SocialAPIs Facebook Search API
  phrasing_intents:
  - id: facebook_search_pages
    intent: Search Facebook pages by keyword
    question: How do I find a Facebook page by brand name?
  - id: facebook_search_people
    intent: Search public Facebook profiles by name
    question: Can I find a person's public Facebook profile by name?
  - id: facebook_search_locations
    intent: Look up Facebook places by name
    question: What is the location_uid for a city or venue?
  - id: facebook_search_posts
    intent: Search public Facebook posts by keyword
    question: How do I find public Facebook posts mentioning a keyword?
  - id: facebook_search_videos
    intent: Search public Facebook videos by keyword
    question: Can I search Facebook videos by keyword?
  phrasing_ops: 5
  slug: socialapis-facebook-search-api
- baseURL: https://api.socialapis.io
  baseurl_source: declared
  description: Instagram profiles, posts, reels, highlights, search and locations.
  name: SocialAPIs Instagram API
  phrasing_intents:
  - id: instagram_get_user_id
    intent: Get an Instagram user ID from a username or link
    question: How do I turn an Instagram username into its long user ID?
  - id: instagram_get_profile_details
    intent: Get an Instagram profile's bio and follower count
    question: What is the bio, follower and post count of an Instagram profile?
  - id: instagram_get_profile_posts
    intent: List an Instagram profile's photos, videos and carousels
    question: How do I pull all the photos and videos from an Instagram profile?
  - id: instagram_get_profile_reels
    intent: List an Instagram profile's reels
    question: How do I get the reels from a profile?
  - id: instagram_get_profile_highlights
    intent: List an Instagram profile's story highlights
    question: What story highlights does an Instagram profile have?
  - id: instagram_get_highlight_details
    intent: Get the stories inside one Instagram highlight
    question: How do I see which stories are in a single highlight?
  - id: instagram_get_post_id
    intent: Extract an Instagram post shortcode from a URL
    question: How do I get the shortcode from an Instagram post link?
  - id: instagram_get_post_details
    intent: Get full details of an Instagram post
    question: How do I get the caption, media URLs and engagement counts of a post?
  phrasing_ops: 13
  slug: socialapis-instagram-api
- baseURL: https://api.socialapis.io
  baseurl_source: declared
  description: Ads, advertisers and ad details from the Meta Ads Library.
  name: SocialAPIs Meta Ads Library API
  phrasing_intents:
  - id: facebook_ads_countries
    intent: List countries ads can be filtered by
    question: Which country codes can I filter the Meta Ad Library by?
  - id: facebook_ads_search
    intent: Search ads in the Meta Ad Library
    question: How do I find political ads on Facebook about a given topic?
  - id: facebook_ads_page_details
    intent: Get an advertiser's ad profile
    question: How many ads has a given advertiser run, and in which countries?
  - id: facebook_ads_archive_details
    intent: Get one archived ad in full
    question: How much did a specific archived ad spend and how many impressions did it get?
  - id: facebook_ads_keywords
    intent: Find advertisers running ads about a keyword
    question: Who is advertising on Facebook about a given keyword?
  phrasing_ops: 5
  slug: socialapis-meta-ads-library-api
- baseURL: https://api.socialapis.io
  baseurl_source: declared
  description: The Other API from SocialAPIs — 1 operation(s) for other.
  name: SocialAPIs Other API
  phrasing_intents:
  - id: facebook_get_album_items
    intent: Get the photos and videos in a Facebook album
    question: How do I pull the pictures and videos from a Facebook album on a page?
  phrasing_ops: 1
  slug: socialapis-other-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/socialapis/capabilities/socialapis-capability-edges.yml
  title: SocialAPIs Business Capability Map
  type: CapabilityMap
  url: capabilities/socialapis-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/socialapis/agentic-access/socialapis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/socialapis-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/socialapis/plans/socialapis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socialapis-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/socialapis/rules/socialapis-rules.yml
  title: ''
  type: Spectral
  url: rules/socialapis-rules.yml
- group: design
  href: https://artifacts.apis.io/socialapis/json-ld/socialapis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/socialapis-context.jsonld
- group: design
  href: https://artifacts.apis.io/socialapis/vocabulary/socialapis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/socialapis-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/socialapis/data-model/socialapis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/socialapis-data-model.yml
- group: design
  href: https://artifacts.apis.io/socialapis/errors/socialapis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/socialapis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/socialapis/conformance/socialapis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/socialapis-conformance.yml
- group: agent
  href: https://artifacts.apis.io/socialapis/llms/socialapis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialapis-llms.txt
- group: agent
  href: https://artifacts.apis.io/socialapis/mcp/socialapis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/socialapis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/socialapis/well-known/socialapis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socialapis-well-known.yml
- group: other
  href: https://artifacts.apis.io/socialapis/hosts/socialapis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialapis-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialapis/vendors/socialapis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialapis-vendors.yml
- group: build
  href: https://artifacts.apis.io/socialapis/packages/socialapis-packages.yml
  title: ''
  type: SDKs
  url: packages/socialapis-packages.yml
- group: build
  href: https://artifacts.apis.io/socialapis/packages/socialapis-packages.yml
  title: ''
  type: Packages
  url: packages/socialapis-packages.yml
- group: auth
  href: https://artifacts.apis.io/socialapis/authentication/socialapis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/socialapis-authentication.yml
- group: auth
  href: https://artifacts.apis.io/socialapis/security/socialapis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialapis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialapis.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://socialapis.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.socialapis.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.socialapis.io/api-reference/facebook
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.socialapis.io/getting-started/quick-start
- group: operate
  title: ''
  type: Support
  url: https://socialapis.io/contact-us
- group: company
  title: ''
  type: Blog
  url: https://socialapis.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SocialAPIsHub
- group: commercial
  title: ''
  type: Pricing
  url: https://socialapis.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://socialapis.io/auth/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://socialapis.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socialapis.io/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/socialapis/workspace
- group: commercial
  href: https://artifacts.apis.io/socialapis/terms/socialapis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/socialapis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/socialapis/privacy/socialapis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/socialapis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/socialapis/eligibility/socialapis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/socialapis-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/socialapis/data-license/socialapis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/socialapis-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/socialapishub/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://socialapis.io/.well-known/agent-skills/index.json
created: '2026-10-18'
description: SocialAPIs provides developers with easy access to Facebook and other social media data through a suite of APIs. The platform offers real-time data on pages, groups, posts, and more, enabling developers to build applications for lead generation, analytics, and social listening. Trusted by over 5,000 developers, SocialAPIs delivers high uptime, fast responses, and comprehensive documentation to help integrate social data into products quickly and reliably.
finops:
- has_sources: true
  method: derived
  name: SocialAPIs Finops
  primary_unit: subscription
  service_category: ''
  slug: socialapis-finops
  template: false
image: https://socialapis.io/og-image.png
jsonld:
- class_count: 1
  name: Socialapis Context
  property_count: 4
  slug: socialapis-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.socialapis.io requiring an API key.
  name: SocialAPIs MCP Server
  slug: socialapis-mcp-yml
modified: '2026-10-18'
name: SocialAPIs
nav: Providers
network: true
overview: 'SocialAPIs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Facebook Groups API, Facebook Marketplace API, and 7 more. Tagged areas include Company, Social Media, Data, and Developers.


  The SocialAPIs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SocialAPIs'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: SocialAPIs Plans Pricing
  plan_count: 5
  slug: socialapis-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: SocialAPIs API Rules
  rule_count: 18
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 0
  slug: socialapis-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 55.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.08
  coverage:
    artifact_dirs: 35
    catalog_earned: 57.0
    catalog_earned_first_party: 12.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 19.7
    contract_quality: 61.7
    developer_ergonomics: 71.4
    discoverability: 66.7
    operational_transparency: 4.8
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/socialapis/socialapis-2026-11-03T143426.png
security:
- kind: authentication
  name: SocialAPIs Authentication
  slug: socialapis-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SocialAPIs Domain Security
  slug: socialapis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: socialapis
tags:
- Company
- Social Media
- Data
- Developers
website: https://socialapis.io/
---
