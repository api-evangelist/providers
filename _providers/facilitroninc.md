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
- description: API for Facilitron's facility management platform, documented at the company's guides.
  name: Facilitron API
  slug: facilitron-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.facilitron.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.facilitron.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.facilitron.com/facility-owners/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.facilitron.com/resources/news
- group: other
  title: ''
  type: Leadership
  url: https://www.facilitron.com/team
- group: start
  title: ''
  type: GettingStarted
  url: https://www.facilitron.com/facility-owners/guide-to-facilities-management
- group: docs
  title: ''
  type: Documentation
  url: https://help.facilitron.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Facilitron
- group: other
  href: https://artifacts.apis.io/facilitroninc/hosts/facilitroninc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/facilitroninc-hosts.yml
- group: other
  href: https://artifacts.apis.io/facilitroninc/vendors/facilitroninc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/facilitroninc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/facilitroninc/security/facilitroninc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facilitroninc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.facilitron.com
coverage:
  checked: '2026-12-18'
  detail: Docs at https://www.facilitron.com/resources/guides return HTML but no OpenAPI/AsyncAPI/GraphQL spec was discoverable.
  evidence:
  - status: 200
    url: https://www.facilitron.com/resources/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Facilitroninc appears in the API Evangelist harvest backlog as a stub entry with no publicly available website, documentation, or detailed corporate information. Attempts to locate an official domain or company page via web search and known documentation sources returned only generic search results and no authoritative site. Consequently, the provider’s identity remains unverified beyond the placeholder entry, and no link-property pointers can be confirmed at this time.
image: https://ik.imagekit.io/facilitron/og/facilitron-og.webp
layout: provider
modified: '2026-12-01'
name: Facilitron
nav: Providers
network: true
overview: 'Facilitron is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Platform, Services, and Facility Management.


  Facilitron''s developer surface includes pricing, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 15.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Facilitron Domain Security
  slug: facilitroninc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: facilitroninc
tags:
- Company
- Technology
- Platform
- Services
- Facility Management
- Scheduling
- Work Order Automation
- CMMS
- Building Automation
- Inspection Tool
- Developer Fees
- Event Ticketing
website: https://www.facilitron.com
---
