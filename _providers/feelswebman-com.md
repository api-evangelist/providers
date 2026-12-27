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
  href: https://artifacts.apis.io/feelswebman-com/security/feelswebman-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/feelswebman-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/feelswebman-com/llms/feelswebman-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feelswebman-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/feelswebman-com/well-known/feelswebman-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/feelswebman-com-security.txt
- group: agent
  href: https://artifacts.apis.io/feelswebman-com/well-known/feelswebman-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feelswebman-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/feelswebman-com/hosts/feelswebman-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feelswebman-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/feelswebman-com/security/feelswebman-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/feelswebman-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/feelswebman-com/security/feelswebman-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feelswebman-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feelswebman.com/
- group: operate
  title: ''
  type: Contact
  url: https://feelswebman.com/contact
- group: other
  title: ''
  type: Imprint
  url: https://feelswebman.com/imprint
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feelswebman.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feelswebman.com/terms
coverage:
  checked: '2026-11-07'
  detail: No public API documentation or contract discovered on the provider's website.
  evidence:
  - status: 200
    url: https://feelswebman.com/
  reason: not-a-software-company
  state: none
created: '2026-11-07'
description: FeelsWebMan is a one‑person AI studio based in Buchholz in der Nordheide near Hamburg, offering web design, web applications and AI‑driven tools. The founder, Christopher Richter, runs projects such as LaunchAmp, a Shopify app, and provides services like SEO checks, GEO checks and custom AI assistants. The site showcases a portfolio of projects, a contact page, and legal information including imprint, privacy and terms. The studio emphasizes hands‑on development with AI agents handling research, building, reviewing and drafting, while the owner retains final control over releases.
image: https://feelswebman.com/favicon.ico
layout: provider
modified: '2026-11-07'
name: FeelsWebMan
nav: Providers
network: true
overview: FeelsWebMan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Web Design, Shopify, Startups, and Germany.
random_paper: 5
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FeelsWebMan Domain Security
  slug: feelswebman-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FeelsWebMan Vulnerability Disclosure
  slug: feelswebman-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: feelswebman-com
tags:
- Artificial Intelligence
- Web Design
- Shopify
- Startups
- Germany
website: https://feelswebman.com/
---
