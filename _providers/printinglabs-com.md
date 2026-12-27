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
- description: API & MCP Documentation for AI Agents | Printing Labs
  name: Printing Labs API
  slug: printing-labs-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/printinglabs-com/llms/printinglabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/printinglabs-com-llms.txt
- group: other
  href: https://artifacts.apis.io/printinglabs-com/hosts/printinglabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/printinglabs-com-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://printinglabs.com/blog/onam-corporate-gifts
- group: start
  title: ''
  type: GettingStarted
  url: https://printinglabs.com/employee-onboarding-kits
- group: auth
  href: https://artifacts.apis.io/printinglabs-com/security/printinglabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/printinglabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://printinglabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://printinglabs.com/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://printinglabs.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://printinglabs.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://printinglabs.com/contact-us
coverage:
  checked: '2026-11-21'
  detail: The developer portal provides HTML documentation but no OpenAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://printinglabs.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Printing Labs provides corporate gifting and employee welcome kits, offering a range of customizable products such as swag, gift boxes, and eco‑friendly corporate gifts. Their platform lets businesses order, personalize, and ship branded items to employees and clients, with options for bulk discounts, design assistance, and integrated payment processing. The company emphasizes quality, sustainability, and seamless ordering experiences for corporate customers.
image: https://printinglabs.com/og-share.jpg
layout: provider
modified: '2026-11-21'
name: Printing Labs
nav: Providers
network: true
overview: 'Printing Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Corporate Gifting, Swag, Employee Onboarding, and Sustainability.


  Printing Labs'' developer surface includes engineering blog, getting-started guide, documentation, support, and 6 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Printing Labs Domain Security
  slug: printinglabs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: printinglabs-com
tags:
- Company
- Corporate Gifting
- Swag
- Employee Onboarding
- Sustainability
website: https://printinglabs.com/
---
