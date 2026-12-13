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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Musixmatch Agentic Access
  operation_count: 16
  slug: musixmatch-agentic-access
  summary_line: 16 operations
api_count: 3
apis:
- baseURL: https://api.musixmatch.com/ws/1.1/
  baseurl_source: declared
  description: The Album API from Musixmatch — 2 operation(s) for album.
  name: Musixmatch Album API
  slug: musixmatch-album-api
- baseURL: https://api.musixmatch.com/ws/1.1/
  baseurl_source: declared
  description: The Artist API from Musixmatch — 4 operation(s) for artist.
  name: Musixmatch Artist API
  slug: musixmatch-artist-api
- baseURL: https://api.musixmatch.com/ws/1.1/
  baseurl_source: declared
  description: The Lyrics API from Musixmatch — 2 operation(s) for lyrics.
  name: Musixmatch Lyrics API
  slug: musixmatch-lyrics-api
- baseURL: https://api.musixmatch.com/ws/1.1/
  baseurl_source: declared
  description: The Snippets API from Musixmatch — 1 operation(s) for snippets.
  name: Musixmatch Snippets API
  slug: musixmatch-snippets-api
- baseURL: https://api.musixmatch.com/ws/1.1/
  baseurl_source: declared
  description: The Subtitle API from Musixmatch — 2 operation(s) for subtitle.
  name: Musixmatch Subtitle API
  slug: musixmatch-subtitle-api
- baseURL: https://api.musixmatch.com/ws/1.1/
  baseurl_source: declared
  description: The Track API from Musixmatch — 5 operation(s) for track.
  name: Musixmatch Track API
  slug: musixmatch-track-api
- baseURL: https://api.musixmatch.com
  baseurl_source: declared
  description: Retrieve top-ranking tracks and artists, typically based on country, as well as lists of available music genres.
  name: Musixmatch Charts API
  slug: musixmatch-charts-api
- baseURL: https://api.musixmatch.com
  baseurl_source: declared
  description: '**For more details on the Enterprise integration refer to the** [official documentation.](https://docs.musixmatch.com/enterprise-integration/introduction)'
  name: Musixmatch Enterprise API
  slug: musixmatch-enterprise-api
- baseURL: https://api.musixmatch.com
  baseurl_source: declared
  description: Match an external piece of information (like a title and artist) to a track in the Musixmatch catalog to retrieve its track ID, lyrics, or syncs.
  name: Musixmatch Matcher API
  slug: musixmatch-matcher-api
artifact_total: 30
collections:
- collection_type: open
  name: Musixmatch Album API
  slug: open-musixmatch-album-api
- collection_type: open
  name: Musixmatch Album Artist API
  slug: open-musixmatch-artist-api
- collection_type: open
  name: Musixmatch Album Lyrics API
  slug: open-musixmatch-lyrics-api
- collection_type: open
  name: Musixmatch Album Snippets API
  slug: open-musixmatch-snippets-api
- collection_type: open
  name: Musixmatch Album Subtitle API
  slug: open-musixmatch-subtitle-api
- collection_type: open
  name: Musixmatch Album Track API
  slug: open-musixmatch-track-api
common:
- group: agent
  href: https://artifacts.apis.io/musixmatch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/musixmatch/rules/musixmatch-rules.yml
  title: ''
  type: Spectral
  url: rules/musixmatch-rules.yml
- group: design
  href: https://artifacts.apis.io/musixmatch/json-ld/musixmatch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/musixmatch-context.jsonld
- group: design
  href: https://artifacts.apis.io/musixmatch/vocabulary/musixmatch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/musixmatch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/musixmatch/data-model/musixmatch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/musixmatch-data-model.yml
- group: design
  href: https://artifacts.apis.io/musixmatch/conformance/musixmatch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/musixmatch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/musixmatch/llms/musixmatch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/musixmatch-llms.txt
- group: other
  href: https://artifacts.apis.io/musixmatch/a2a/musixmatch-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/musixmatch-a2a.yml
- group: auth
  href: https://artifacts.apis.io/musixmatch/well-known/musixmatch-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/musixmatch-support-security.txt
- group: agent
  href: https://artifacts.apis.io/musixmatch/well-known/musixmatch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/musixmatch-well-known.yml
- group: other
  href: https://artifacts.apis.io/musixmatch/hosts/musixmatch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/musixmatch-hosts.yml
- group: build
  href: https://artifacts.apis.io/musixmatch/integrations/musixmatch-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/musixmatch-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/musixmatch/vendors/musixmatch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/musixmatch-vendors.yml
- group: build
  href: https://artifacts.apis.io/musixmatch/packages/musixmatch-packages.yml
  title: ''
  type: SDKs
  url: packages/musixmatch-packages.yml
- group: build
  href: https://artifacts.apis.io/musixmatch/packages/musixmatch-packages.yml
  title: ''
  type: Packages
  url: packages/musixmatch-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.musixmatch.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.musixmatch.com/status/main
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.musixmatch.com/plans
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.musixmatch.com/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.musixmatch.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/musixmatch/plans/musixmatch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/musixmatch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/musixmatch/rate-limits/musixmatch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/musixmatch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/musixmatch/finops/musixmatch-finops.yml
  title: ''
  type: FinOps
  url: finops/musixmatch-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.musixmatch.com/
- group: agent
  href: https://artifacts.apis.io/musixmatch/agentic-access/musixmatch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/musixmatch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/musixmatch/security/musixmatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/musixmatch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/musixmatch/authentication/musixmatch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/musixmatch-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/musixmatch
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/musixmatch
- group: start
  title: ''
  type: Portal
  url: https://developer.musixmatch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.musixmatch.com/documentation
- group: start
  title: ''
  type: Login
  url: https://developer.musixmatch.com/login
- group: company
  title: ''
  type: Blog
  url: https://blog.musixmatch.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.musixmatch.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/musixmatch/privacy/musixmatch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/musixmatch-privacy-policy.yml
created: '2024-06-07'
description: Musixmatch is a global music data, technology and services company that provides music intelligence, rights administration, and tools to ensure accurate attribution, discovery, and monetisation of music worldwide. It serves publishers, songwriters, platforms, and distributors, offering a large verified lyrics catalog, royalty management, and data solutions across 250+ languages, trusted by hundreds of thousands of music publishers and millions of songwriters.
finops:
- has_sources: false
  method: generated
  name: Musixmatch Finops
  primary_unit: request
  service_category: API
  slug: musixmatch-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/musixmatch.png
json_schemas:
- name: a Album object
  property_count: 22
  slug: musixmatch-album
- name: a Artist object
  property_count: 18
  slug: musixmatch-artist
- name: a Lyrics object
  property_count: 18
  slug: musixmatch-lyrics
- name: a Snippet object
  property_count: 9
  slug: musixmatch-snippet
- name: a Subtitle object
  property_count: 13
  slug: musixmatch-subtitle
- name: a Track object
  property_count: 35
  slug: musixmatch-track
jsonld:
- class_count: 6
  name: Musixmatch Context
  property_count: 76
  slug: musixmatch-context
layout: provider
modified: '2026-05-19'
name: Musixmatch
nav: Providers
network: true
overview: 'Musixmatch publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Album API, Artist API, Lyrics API, and 6 more. Tagged areas include Lyrics, Music, Translation, Data, and Royalties.


  The Musixmatch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Musixmatch''s developer surface includes support, pricing, getting-started guide, API reference, authentication, developer portal, documentation, and 28 more developer resources.'
plans:
- name: Musixmatch Plans Pricing
  plan_count: 3
  slug: musixmatch-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Musixmatch Rate Limits
  slug: musixmatch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Musixmatch API Rules
  rule_count: 66
  severity_counts:
    error: 55
    hint: 0
    info: 6
    warn: 5
  slug: musixmatch-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.09
  coverage:
    artifact_dirs: 31
    catalog_earned: 68.2
    catalog_earned_first_party: 0.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 18.6
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 60.8
    developer_ergonomics: 64.5
    discoverability: 89.3
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 33.3
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/musixmatch/musixmatch-2026-06-20T185906.png
security:
- kind: authentication
  name: Musixmatch Authentication
  slug: musixmatch-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Musixmatch Domain Security
  slug: musixmatch-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 1
skills:
- name: musixmatch-track-get-lyrics
  slug: musixmatch-track-get-lyrics
slug: musixmatch
tags:
- Lyrics
- Music
- Translation
- Data
- Royalties
- Catalog
- Music Tech
website: https://www.musixmatch.com/
---
