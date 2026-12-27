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
- description: Passthrough provides APIs for subscription documents, financial crime compliance, and fund operations as described on their developer portal.
  name: Passthrough API
  slug: passthrough-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://security.passthrough.com/
- group: agent
  href: https://artifacts.apis.io/passthrough/llms/passthrough-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/passthrough-llms.txt
- group: agent
  href: https://artifacts.apis.io/passthrough/well-known/passthrough-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/passthrough-well-known.yml
- group: other
  href: https://artifacts.apis.io/passthrough/hosts/passthrough-hosts.yml
  title: ''
  type: Hosts
  url: hosts/passthrough-hosts.yml
- group: other
  href: https://artifacts.apis.io/passthrough/vendors/passthrough-vendors.yml
  title: ''
  type: Vendors
  url: vendors/passthrough-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.passthrough.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.passthrough.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.passthrough.com/
- group: auth
  title: ''
  type: Security
  url: https://www.passthrough.com/may-23-updates/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.passthrough.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.passthrough.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.passthrough.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.passthrough.com/
- group: auth
  href: https://artifacts.apis.io/passthrough/security/passthrough-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/passthrough-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/passthrough/security/passthrough-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/passthrough-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.passthrough.com
coverage:
  checked: '2026-12-18'
  detail: Developer portal https://dev.passthrough.com/ provides documentation but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://app.passthrough.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Passthrough provides a refreshingly simple, remarkably fast approach to investor onboarding, automating fund workflows from start to finish. Their platform helps funds manage investor onboarding, compliance, and documentation, reducing paperwork and accelerating capital deployment. By offering APIs for subscription documents, financial crime compliance, and other fund operations, Passthrough enables seamless integration into existing fintech stacks, improving efficiency and transparency for investment managers.
image: https://cdn.prod.website-files.com/63c598294f077598f7c3623c/64721f7fa313b6e7528dd333_Graph%20image%20main.png
layout: provider
modified: '2026-12-18'
name: Passthrough
nav: Providers
network: true
overview: 'Passthrough is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Fund Management, Onboarding, and Automation.


  Passthrough''s developer surface includes support, engineering blog, documentation, and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 18.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Passthrough Domain Security
  slug: passthrough-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Passthrough Trust Center
  slug: passthrough-trust-center
  summary_line: SOC 2, GDPR
slug: passthrough
tags:
- Fintech
- Fund Management
- Onboarding
- Automation
website: https://www.passthrough.com
---
