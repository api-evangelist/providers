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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is provided at the Guides page, describing endpoints for cash application, AR inbox, collections, and reporting.
  name: Fazeshift API
  slug: fazeshift-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.fazeshift.com/security
- group: design
  href: https://artifacts.apis.io/fazeshift/conformance/fazeshift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fazeshift-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fazeshift/llms/fazeshift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fazeshift-llms.txt
- group: agent
  href: https://artifacts.apis.io/fazeshift/well-known/fazeshift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fazeshift-well-known.yml
- group: other
  href: https://artifacts.apis.io/fazeshift/hosts/fazeshift-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fazeshift-hosts.yml
- group: other
  href: https://artifacts.apis.io/fazeshift/vendors/fazeshift-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fazeshift-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fazeshift.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.fazeshift.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://www.fazeshift.com/status
- group: start
  title: ''
  type: SignUp
  url: https://www.fazeshift.com/partners/register
- group: auth
  title: ''
  type: Security
  url: https://www.fazeshift.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fazeshift.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fazeshift.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.fazeshift.com/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://www.fazeshift.com/guides
- group: company
  title: ''
  type: Blog
  url: https://www.fazeshift.com/blog
- group: auth
  href: https://artifacts.apis.io/fazeshift/security/fazeshift-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fazeshift-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fazeshift/security/fazeshift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fazeshift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fazeshift.com/
created: '2026-12-01'
description: Fazeshift provides AI‑driven automation for accounts receivable, using intelligent agents to collect cash, apply payments, resolve disputes and handle exceptions that traditionally require manual effort. The platform offers modules for cash application, AR inbox, collections, and reporting, targeting industries such as field services, staffing, construction, wholesale, logistics, manufacturing, technology and more. Fazeshift emphasizes security with SOC 2 compliance and integrates with ERP and accounting systems to streamline cash flow and improve financial operations.
image: https://www.fazeshift.com/opengraph-image
layout: provider
modified: '2026-12-01'
name: Fazeshift
nav: Providers
network: true
overview: 'Fazeshift is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, Automation, and Accounts Receivable.


  Fazeshift''s developer surface includes support, signup flow, pricing, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Fazeshift Plans Pricing
  plan_count: 0
  slug: fazeshift-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 24.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.01
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fazeshift Domain Security
  slug: fazeshift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fazeshift Trust Center
  slug: fazeshift-trust-center
  summary_line: SOC 2, GDPR
slug: fazeshift
tags:
- Company
- Artificial Intelligence
- Finance
- Automation
- Accounts Receivable
- Software-as-a-Service
website: https://www.fazeshift.com/
---
