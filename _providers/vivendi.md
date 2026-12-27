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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/vivendi/hosts/vivendi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vivendi-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vivendi/security/vivendi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vivendi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vivendi.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vivendi.com/en/footer/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vivendi.com/en/footer/data-and-content-protection-charter/
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://www.vivendi.com/en/accessibility/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.vivendi.com/en/footer/data-and-content-protection-charter/
- group: commercial
  href: https://artifacts.apis.io/vivendi/terms/vivendi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vivendi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vivendi/privacy/vivendi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vivendi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vivendi/eligibility/vivendi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vivendi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vivendi/ai-preferences/vivendi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vivendi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vivendi/data-license/vivendi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vivendi-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: 'vivendi.com is the corporate, investor and press site of a media holding company: no developer, docs or API host resolves (api., developer., developers., docs.vivendi.com all NXDOMAIN) and the site serves 404 for /openapi.json, /swagger.json, /graphql, /wp-json/ and /llms.txt.'
  evidence:
  - status: 200
    url: https://www.vivendi.com/
  - status: 404
    url: https://www.vivendi.com/openapi.json
  - status: 404
    url: https://www.vivendi.com/graphql
  - status: 404
    url: https://www.vivendi.com/llms.txt
  - status: 403
    url: https://www.vivendi.com/.well-known/agent-card.json
  - status: NXDOMAIN
    url: https://api.vivendi.com/
  reason: not-a-software-company
  state: none
created: '2026-11-04'
description: 'Vivendi is a Paris-based content, media and entertainment group (Vivendi SE) that holds a portfolio of listed and unlisted assets: Gameloft (wholly owned video-game publisher), V Collection (luxury media), and minority stakes in Universal Music Group, Banijay, Lagardère, MediaForEurope, Prisma Media and Prisa. Its website is a corporate, investor and press site; the group publishes no public API, SDK or developer program of its own.'
image: https://www.vivendi.com/wp-content/uploads/2024/12/Visuel_def.jpg
layout: provider
modified: '2026-11-04'
name: Vivendi
nav: Providers
network: true
overview: Vivendi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Entertainment, Holding Company, and Investor Relations.
random_paper: 37
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vivendi Domain Security
  slug: vivendi-domain-security
  summary_line: DNSSEC · DMARC
slug: vivendi
tags:
- Company
- Media
- Entertainment
- Holding Company
- Investor Relations
- Video Games
- Publishing
- France
website: https://www.vivendi.com
---
