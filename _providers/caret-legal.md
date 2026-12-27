---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/caret-legal/plans/caret-legal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/caret-legal-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/caret-legal/llms/caret-legal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caret-legal-llms.txt
- group: agent
  href: https://artifacts.apis.io/caret-legal/well-known/caret-legal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/caret-legal-well-known.yml
- group: other
  href: https://artifacts.apis.io/caret-legal/hosts/caret-legal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caret-legal-hosts.yml
- group: other
  href: https://artifacts.apis.io/caret-legal/vendors/caret-legal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/caret-legal-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://caretlegal.com/terms-of-service/
- group: auth
  title: ''
  type: Security
  url: https://caretlegal.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caretlegal.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/caret-legal/security/caret-legal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caret-legal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caretlegal.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.caretlegal.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://caretlegal.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://caretlegal.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://support.caretlegal.com/hc/en-us
- group: commercial
  href: https://artifacts.apis.io/caret-legal/terms/caret-legal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caret-legal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caret-legal/privacy/caret-legal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caret-legal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/caret-legal/eligibility/caret-legal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/caret-legal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/caret-legal/ai-preferences/caret-legal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/caret-legal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/caret-legal/data-license/caret-legal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/caret-legal-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: The provider's documentation site provides only HTML pages without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://caretlegal.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: CARET Legal provides cloud‑based legal practice management software designed to streamline case handling, automate workflows, and integrate billing, document management, and client communication. The platform serves law firms of all sizes, offering features such as case management, reporting and analytics, secure document storage, and mobile access, all hosted securely in the cloud.
image: https://caretlegal.com/wp-content/uploads/2023/06/CARET_Link_Share_Image_Option3.png
layout: provider
modified: '2026-10-28'
name: CARET Legal
nav: Providers
network: true
overview: 'CARET Legal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Software-as-a-Service, Cloud, and Practice Management.


  CARET Legal''s developer surface includes engineering blog, pricing, support, and 16 more developer resources.'
plans:
- name: CARET Legal Plans Pricing
  plan_count: 3
  slug: caret-legal-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 23.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.91
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caret-legal/caret-legal-2026-11-03T123334.png
security:
- kind: domain-security
  name: CARET Legal Domain Security
  slug: caret-legal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: caret-legal
tags:
- Company
- Legal Tech
- Software-as-a-Service
- Cloud
- Practice Management
website: https://caretlegal.com/
---
