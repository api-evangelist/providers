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
api_count: 1
apis:
- description: Greenfly content operations platform API
  name: Greenfly API
  slug: greenfly-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/greenfly
- group: auth
  href: https://artifacts.apis.io/greenfly/well-known/greenfly-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/greenfly-security.txt
- group: agent
  href: https://artifacts.apis.io/greenfly/well-known/greenfly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/greenfly-well-known.yml
- group: other
  href: https://artifacts.apis.io/greenfly/hosts/greenfly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greenfly-hosts.yml
- group: other
  href: https://artifacts.apis.io/greenfly/vendors/greenfly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greenfly-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greenfly.com/legal/terms.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.greenfly.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://portal.greenfly.com/privacypolicy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.greenfly.com/
- group: auth
  href: https://artifacts.apis.io/greenfly/security/greenfly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/greenfly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/greenfly/security/greenfly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenfly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.greenfly.com/
coverage:
  detail: Portal pages render via JavaScript, no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://portal.greenfly.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Greenfly is a high‑performance content operations platform trusted by the world’s most iconic sports leagues, entertainment companies, and brands. It captures, organizes, and distributes short‑form digital media in real time, turning content into a line of revenue. The platform leverages AI‑powered tagging, automated workflows, and real‑time distribution to accelerate fan engagement and measurable returns.
layout: provider
modified: '2026-12-02'
name: Greenfly
nav: Providers
network: true
overview: Greenfly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Content, Media, Sports, and Entertainment.
random_paper: 20
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 14.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 23.8
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greenfly/greenfly-2026-12-08T213225.png
security:
- kind: domain-security
  name: Greenfly Domain Security
  slug: greenfly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Greenfly Vulnerability Disclosure
  slug: greenfly-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: greenfly
tags:
- Company
- Content
- Media
- Sports
- Entertainment
website: https://www.greenfly.com/
---
