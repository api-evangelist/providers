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
  href: https://artifacts.apis.io/businessonbot/hosts/businessonbot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/businessonbot-hosts.yml
- group: other
  href: https://artifacts.apis.io/businessonbot/vendors/businessonbot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/businessonbot-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.businessonbot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.businessonbot.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/businessonbot/security/businessonbot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/businessonbot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.businessonbot.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.businessonbot.com/
coverage:
  checked: '2026-12-13'
  detail: The provider's website does not expose any machine‑readable API specification despite marketing an API.
  evidence:
  - status: 404
    url: https://www.businessonbot.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: BusinessOnBot provides an AI‑powered omnichannel platform that unifies marketing, support, and commerce interactions across channels such as WhatsApp, Instagram, Email, SMS, RCS, and web/app chat. Designed for D2C brands and enterprises, it replaces multiple disparate tools with a single inbox, enabling businesses to engage, convert, and retain customers efficiently. The solution offers a unified dashboard, automation, and analytics to boost growth and streamline customer communication.
layout: provider
modified: '2026-12-13'
name: BusinessOnBot
nav: Providers
network: true
overview: 'BusinessOnBot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Omnichannel, Marketing, and Support.


  BusinessOnBot''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BusinessOnBot Domain Security
  slug: businessonbot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: businessonbot
tags:
- Company
- Artificial Intelligence
- Omnichannel
- Marketing
- Support
- Commerce
website: https://www.businessonbot.com/
---
