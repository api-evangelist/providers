---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Sunlight API gives payments platforms programmatic access to its agentic portal payment and card-on-file update services. The reference is hosted on a password-protected ReadMe portal and no machi
  name: Sunlight API
  slug: sunlight-api
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.sunlightapi.com/security
- group: auth
  href: https://artifacts.apis.io/sunlightapi-com/security/sunlightapi-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sunlightapi-com-trust-center.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://sunlightapi.checkly-dashboards.com/
- group: design
  href: https://artifacts.apis.io/sunlightapi-com/lifecycle/sunlightapi-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sunlightapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sunlightapi-com/conformance/sunlightapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sunlightapi-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/sunlightapi-com/hosts/sunlightapi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sunlightapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sunlightapi-com/vendors/sunlightapi-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sunlightapi-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.sunlightapi.com/
- group: auth
  href: https://artifacts.apis.io/sunlightapi-com/security/sunlightapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunlightapi-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sunlightapi.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.sunlightapi.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sunlightapi.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sunlightapi.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sunlightapi.com/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.sunlightapi.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Every "API Documentation" link on sunlightapi.com goes to a ReadMe portal at docs.sunlightapi.com that redirects all paths (including /llms.txt and /openapi.json) to a /password prompt, and the observed API host api.sunlightapi.com answers 403, so no reference or contract is public.
  evidence:
  - status: 200
    url: https://docs.sunlightapi.com/
  - status: 200
    url: https://docs.sunlightapi.com/password?redirect=/
  - status: 200
    url: https://docs.sunlightapi.com/openapi.json
  - status: 403
    url: https://api.sunlightapi.com/
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Sunlight is a Y Combinator-backed B2B payments infrastructure company that uses AI agents to automate card payments for fintechs, banks, card issuers and payables platforms. Its Agentic Portal Payments product analyzes bill data, navigates supplier portals and submits card payments without supplier onboarding, and its Card-on-File Updates product sets a platform's virtual cards as the default payment method inside vendor portals to grow interchange revenue. Sunlight states it is SOC 2 Type II audited and PCI DSS certified; its API documentation is password-protected.
image: https://www.sunlightapi.com/lovable-uploads/bf57603e-b05e-408a-a3ac-70a5af209a73.png
layout: provider
modified: '2026-12-24'
name: Sunlight
nav: Providers
network: true
overview: 'Sunlight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, B2B Payments, Accounts Payable, and Virtual Cards.


  Sunlight''s developer surface includes documentation and 14 more developer resources.'
plans:
- name: Sunlight Plans Pricing
  plan_count: 0
  slug: sunlightapi-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Sunlight Rate Limits
  slug: sunlightapi-com-rate-limits
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 19.5
      score: 30.8
      weight: 0.15
    base: 18.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 14.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sunlight Domain Security
  slug: sunlightapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sunlight Trust Center
  slug: sunlightapi-com-trust-center
  summary_line: SOC 2 Type II, PCI DSS
slug: sunlightapi-com
tags:
- Company
- Payments
- B2B Payments
- Accounts Payable
- Virtual Cards
- Interchange
- Artificial Intelligence
- Agentic Payments
- Fintech
website: https://www.sunlightapi.com/
---
