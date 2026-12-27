---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cloudimperiumgames/security/cloudimperiumgames-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cloudimperiumgames-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/cloudimperiumgames/hosts/cloudimperiumgames-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudimperiumgames-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudimperiumgames.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://cloudimperiumgames.com/pages/press
- group: company
  title: ''
  type: Blog
  url: https://cloudimperiumgames.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudimperiumgames
- group: auth
  href: https://artifacts.apis.io/cloudimperiumgames/security/cloudimperiumgames-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudimperiumgames-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudimperiumgames/security/cloudimperiumgames-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudimperiumgames-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudimperiumgames.com
- group: other
  href: https://artifacts.apis.io/cloudimperiumgames/privacy/cloudimperiumgames-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudimperiumgames-privacy-policy.yml
coverage:
  checked: '2026-10-09'
  detail: Attempted to fetch OpenAPI spec at https://api.cloudimperiumgames.com/openapi.json but host was unreachable (DNS error).
  evidence:
  - status: DNS_ERROR
    url: https://api.cloudimperiumgames.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-09'
description: Cloud Imperium Games (CIG) is a game development studio founded in 2012 by Chris Roberts, creating ambitious space simulation titles such as Star Citizen and Squadron 42. Based in Austin, Texas with additional studios worldwide, CIG engages a large community of backers and fans, operating with a focus on immersive storytelling, cutting‑edge technology, and ongoing development updates. The company also runs a robust online presence, including a blog, privacy policy, legal information, and support channels for its players and partners.
layout: provider
modified: '2026-10-09'
name: Cloudimperiumgames
nav: Providers
network: true
overview: 'Cloudimperiumgames is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Video Games, Star Citizen, and Squadron42.


  Cloudimperiumgames'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 9.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudimperiumgames/cloudimperiumgames-2026-11-03T124519.png
security:
- kind: domain-security
  name: Cloudimperiumgames Domain Security
  slug: cloudimperiumgames-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Cloudimperiumgames Vulnerability Disclosure
  slug: cloudimperiumgames-vulnerability-disclosure
  summary_line: no policy recorded
slug: cloudimperiumgames
tags:
- Company
- Gaming
- Video Games
- Star Citizen
- Squadron42
- Community
website: https://cloudimperiumgames.com
---
