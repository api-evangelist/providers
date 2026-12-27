---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: MusicBrainz Agentic Access
  operation_count: 36
  slug: musicbrainz-agentic-access
  summary_line: 36 operations · 6 acting
api_count: 16
apis:
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  description: Lookup, browse, and search for geographic areas (countries, cities, etc.).
  name: MusicBrainz Areas API
  slug: musicbrainz-areas-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  description: Lookup, browse, and search for artists (people, bands, orchestras).
  name: MusicBrainz Artists API
  slug: musicbrainz-artists-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  description: Authenticated user collections of entities.
  name: MusicBrainz Collections API
  slug: musicbrainz-collections-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  description: Lookup, browse, and search for music events (concerts, festivals, etc.).
  name: MusicBrainz Events API
  slug: musicbrainz-events-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  conformant_ops: 1
  description: List the curated genre taxonomy.
  name: MusicBrainz Genres API
  slug: musicbrainz-genres-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  conformant_ops: 0
  description: Non-MBID lookups by ISRC, ISWC, and DiscID.
  name: MusicBrainz Identifiers API
  slug: musicbrainz-identifiers-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  description: Lookup and search for instruments used in recordings.
  name: MusicBrainz Instruments API
  slug: musicbrainz-instruments-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  description: Lookup, browse, and search for record labels.
  name: MusicBrainz Labels API
  slug: musicbrainz-labels-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  description: Lookup, browse, and search for places (venues, studios, etc.).
  name: MusicBrainz Places API
  slug: musicbrainz-places-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  description: Lookup, browse, and search for recordings (distinct audio captures of a performance).
  name: MusicBrainz Recordings API
  slug: musicbrainz-recordings-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  description: Lookup, browse, and search for release groups (logical grouping of releases).
  name: MusicBrainz Release Groups API
  slug: musicbrainz-release-groups-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  description: Lookup, browse, and search for releases (specific issues of an album).
  name: MusicBrainz Releases API
  slug: musicbrainz-releases-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  description: Lookup, browse, and search for series (ordered groups of entities).
  name: MusicBrainz Series API
  slug: musicbrainz-series-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  description: Authenticated submission of tags, ratings, barcodes, and ISRCs.
  name: MusicBrainz Submission API
  slug: musicbrainz-submission-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  conformant_ops: 0
  description: Lookup URLs linked to other MusicBrainz entities.
  name: MusicBrainz URLs API
  slug: musicbrainz-urls-api
- baseURL: https://musicbrainz.org/ws/2
  baseurl_source: declared
  description: Lookup, browse, and search for musical works (abstract compositions).
  name: MusicBrainz Works API
  slug: musicbrainz-works-api
artifact_total: 69
collections:
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas API
  slug: postman-musicbrainz-areas-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas Artists API
  slug: postman-musicbrainz-artists-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas Collections API
  slug: postman-musicbrainz-collections-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas Events API
  slug: postman-musicbrainz-events-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas Genres API
  slug: postman-musicbrainz-genres-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas Identifiers API
  slug: postman-musicbrainz-identifiers-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas Instruments API
  slug: postman-musicbrainz-instruments-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas Labels API
  slug: postman-musicbrainz-labels-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas Places API
  slug: postman-musicbrainz-places-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas Recordings API
  slug: postman-musicbrainz-recordings-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas Release Groups API
  slug: postman-musicbrainz-release-groups-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas Releases API
  slug: postman-musicbrainz-releases-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas Series API
  slug: postman-musicbrainz-series-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas Submission API
  slug: postman-musicbrainz-submission-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas URLs API
  slug: postman-musicbrainz-urls-api
- collection_type: postman
  name: MusicBrainz Web Service v2 Areas Works API
  slug: postman-musicbrainz-works-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas API
  slug: open-musicbrainz-areas-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas Artists API
  slug: open-musicbrainz-artists-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas Collections API
  slug: open-musicbrainz-collections-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas Events API
  slug: open-musicbrainz-events-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas Genres API
  slug: open-musicbrainz-genres-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas Identifiers API
  slug: open-musicbrainz-identifiers-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas Instruments API
  slug: open-musicbrainz-instruments-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas Labels API
  slug: open-musicbrainz-labels-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas Places API
  slug: open-musicbrainz-places-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas Recordings API
  slug: open-musicbrainz-recordings-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas Release Groups API
  slug: open-musicbrainz-release-groups-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas Releases API
  slug: open-musicbrainz-releases-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas Series API
  slug: open-musicbrainz-series-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas Submission API
  slug: open-musicbrainz-submission-api
- collection_type: open
  name: MusicBrainz Web Service v2 Areas URLs API
  slug: open-musicbrainz-urls-api
- collection_type: open
  name: MusicBrainz Web Service v2
  slug: open-musicbrainz-web-service
- collection_type: open
  name: MusicBrainz Web Service v2 Areas Works API
  slug: open-musicbrainz-works-api
common:
- group: agent
  href: https://artifacts.apis.io/musicbrainz/well-known/musicbrainz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/musicbrainz-well-known.yml
- group: operate
  href: https://artifacts.apis.io/musicbrainz/rate-limits/musicbrainz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/musicbrainz-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/musicbrainz/rules/musicbrainz-rules.yml
  title: ''
  type: Spectral
  url: rules/musicbrainz-rules.yml
- group: design
  href: https://artifacts.apis.io/musicbrainz/rules/musicbrainz-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/musicbrainz-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/musicbrainz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/musicbrainz/data-model/musicbrainz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/musicbrainz-data-model.yml
- group: design
  href: https://artifacts.apis.io/musicbrainz/errors/musicbrainz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/musicbrainz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/musicbrainz/conformance/musicbrainz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/musicbrainz-conformance.yml
- group: other
  href: https://artifacts.apis.io/musicbrainz/hosts/musicbrainz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/musicbrainz-hosts.yml
- group: build
  href: https://artifacts.apis.io/musicbrainz/integrations/musicbrainz-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/musicbrainz-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/musicbrainz/packages/musicbrainz-packages.yml
  title: ''
  type: Packages
  url: packages/musicbrainz-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://musicbrainz.org/register?returnto=%2F
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/metabrainz/musicbrainz-docker/releases/tag/v-2026-12-03.0
- group: start
  title: ''
  type: GettingStarted
  url: https://musicbrainz.org/doc/MusicBrainz_Server/Setup
- group: commercial
  href: https://artifacts.apis.io/musicbrainz/plans/musicbrainz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/musicbrainz-plans-pricing.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/metabrainz/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/metabrainz/musicbrainz-server/blob/master/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/musicbrainz/overview
- group: agent
  href: https://artifacts.apis.io/musicbrainz/agentic-access/musicbrainz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/musicbrainz-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/musicbrainz/security/musicbrainz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/musicbrainz-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/musicbrainz/authentication/musicbrainz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/musicbrainz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/musicbrainz/scopes/musicbrainz-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/musicbrainz-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://musicbrainz.org/
- group: other
  title: ''
  type: Foundation
  url: https://metabrainz.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/metabrainz
- group: docs
  title: ''
  type: Documentation
  url: https://musicbrainz.org/doc/MusicBrainz_API
- group: other
  title: ''
  type: Developer
  url: https://musicbrainz.org/doc/Developer_Resources
- group: operate
  title: ''
  type: Forums
  url: https://community.metabrainz.org/
- group: company
  title: ''
  type: Blog
  url: https://blog.metabrainz.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metabrainz.org/social-contract
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metabrainz.org/privacy
- group: commercial
  title: ''
  type: License
  url: https://musicbrainz.org/doc/About/Data_License
- group: other
  title: ''
  type: Donate
  url: https://metabrainz.org/donate
- group: other
  title: ''
  type: Database
  url: https://musicbrainz.org/doc/MusicBrainz_Database
- group: docs
  title: ''
  type: Schema
  url: https://musicbrainz.org/doc/MusicBrainz_Database/Schema
- group: other
  title: ''
  type: Download
  url: https://musicbrainz.org/doc/MusicBrainz_Database/Download
- group: other
  title: ''
  type: Replication
  url: https://musicbrainz.org/doc/Replication_Mechanics
- group: other
  title: ''
  type: Identifiers
  url: https://musicbrainz.org/doc/MusicBrainz_Identifier
- group: docs
  title: ''
  type: StyleGuide
  url: https://musicbrainz.org/doc/Style
- group: other
  title: ''
  type: API
  url: https://musicbrainz.org/doc/MusicBrainz_API
- group: operate
  title: ''
  type: RateLimits
  url: https://musicbrainz.org/doc/MusicBrainz_API/Rate_Limiting
- group: build
  title: MusicBrainz Server (canonical implementation)
  type: GitHubRepository
  url: https://github.com/metabrainz/musicbrainz-server
- group: build
  title: MusicBrainz Docker (self-hosted replica)
  type: GitHubRepository
  url: https://github.com/metabrainz/musicbrainz-docker
- group: build
  title: MusicBrainz Documentation Source
  type: GitHubRepository
  url: https://github.com/metabrainz/musicbrainz-docs
- group: build
  title: MMD RELAX NG Schema
  type: GitHubRepository
  url: https://github.com/metabrainz/mmd-schema
- group: build
  title: libdiscid (DiscID computation)
  type: CLI
  url: https://github.com/metabrainz/libdiscid
- group: build
  title: MusicBrainz Picard (Tagger)
  type: Tools
  url: https://picard.musicbrainz.org/
- group: build
  title: MCP Server (community)
  type: Tools
  url: https://github.com/usercourses63/musicbrainz-mcp-server
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/metabrainz/musicbrainz-server
- group: other
  title: MusicBrainz Android
  type: Mobile
  url: https://github.com/metabrainz/musicbrainz-android
- group: other
  title: MusicBrainz iOS
  type: Mobile
  url: https://github.com/metabrainz/musicbrainz-ios
- group: other
  title: ListenBrainz
  type: SisterProject
  url: https://listenbrainz.org/
- group: other
  title: Cover Art Archive
  type: SisterProject
  url: https://coverartarchive.org/
- group: other
  title: CritiqueBrainz
  type: SisterProject
  url: https://critiquebrainz.org/
- group: other
  title: BookBrainz
  type: SisterProject
  url: https://bookbrainz.org/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  href: https://artifacts.apis.io/musicbrainz/terms/musicbrainz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/musicbrainz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/musicbrainz/privacy/musicbrainz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/musicbrainz-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/musicbrainz/data-license/musicbrainz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/musicbrainz-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: API documentation page renders via JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://musicbrainz.org/doc/MusicBrainz_API
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-28'
description: MusicBrainz is an open-source, community-maintained music encyclopedia operated by the MetaBrainz Foundation, a US 501(c)(3) non-profit. It collects metadata about artists, releases, recordings, works, labels, places, areas, events, instruments, series, URLs, and the relationships between them, then exposes the catalog through a free public REST web service at https://musicbrainz.org/ws/2/. The dataset itself is released under CC0 (core data) and CC-BY-NC-SA (supplemental tables), the schema is open, and full database dumps and a live replication feed are available. The web service is read-mostly with authenticated submission endpoints for tags, ratings, collections, barcodes, and ISRCs, and is rate-limited to one request per IP per second with a mandatory descriptive User-Agent header.
examples:
- key_count: 3
  name: MusicBrainz Lookup Artist Example
  slug: musicbrainz-lookup-artist-example
- key_count: 3
  name: MusicBrainz Lookup Discid Example
  slug: musicbrainz-lookup-discid-example
- key_count: 3
  name: MusicBrainz Lookup Isrc Example
  slug: musicbrainz-lookup-isrc-example
- key_count: 3
  name: MusicBrainz Search Recordings Example
  slug: musicbrainz-search-recordings-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/musicbrainz.png
json_schemas:
- name: MusicBrainz Artist
  property_count: 19
  slug: musicbrainz-artist
- name: MusicBrainz Recording
  property_count: 12
  slug: musicbrainz-recording
- name: MusicBrainz Release
  property_count: 20
  slug: musicbrainz-release
- name: MusicBrainz Work
  property_count: 12
  slug: musicbrainz-work
json_structures:
- name: MusicBrainz Artist Structure
  property_count: 0
  slug: musicbrainz-artist-structure
jsonld:
- class_count: 88
  name: Musicbrainz Context
  property_count: 7
  slug: musicbrainz-context
layout: provider
modified: '2026-05-29'
name: MusicBrainz
nav: Providers
network: true
overview: 'MusicBrainz is listed with 16 APIs on the [APIs.io](https://apis.io/) network, including Areas API, Artists API, Collections API, and 13 more. Tagged areas include Music, Metadata, Encyclopedia, Open Data, and Catalog.


  The MusicBrainz catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  MusicBrainz''s developer surface includes signup flow, changelog, getting-started guide, authentication, documentation, engineering blog, CLI, and 52 more developer resources.'
plans:
- name: MusicBrainz Plans Pricing
  plan_count: 3
  slug: musicbrainz-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: MusicBrainz Rate Limits
  slug: musicbrainz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: MusicBrainz — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: musicbrainz-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: MusicBrainz API Rules
  rule_count: 22
  severity_counts:
    error: 10
    hint: 0
    info: 3
    warn: 9
  slug: musicbrainz-rules
scopes:
- name: MusicBrainz Scopes
  scope_count: 7
  slug: musicbrainz-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 13.3
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.42
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 33.1
    developer_ergonomics: 60.9
    discoverability: 71.4
    operational_transparency: 26.2
  previous_composite: 45.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 17
      marker_coverage: 100.0
      total: 17
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/musicbrainz/musicbrainz-2026-06-20T185906.png
security:
- kind: authentication
  name: MusicBrainz Authentication
  slug: musicbrainz-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: MusicBrainz Domain Security
  slug: musicbrainz-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: lookup-artist
  slug: musicbrainz-lookup-artist
  url: https://artifacts.apis.io/musicbrainz/skills/musicbrainz-lookup-artist.md
- name: musicbrainz-submit-user-data
  slug: musicbrainz-submit-user-data
  url: https://artifacts.apis.io/musicbrainz/skills/musicbrainz-submit-user-data.md
slug: musicbrainz
tags:
- Music
- Metadata
- Encyclopedia
- Open Data
- Catalog
- Identifiers
- ISRC
- ISWC
- MBID
- DiscID
- Artists
- Releases
- Recording
- Works
- Labels
- Cover Art
- Open Source
- Non-Profit
website: https://musicbrainz.org/
---
