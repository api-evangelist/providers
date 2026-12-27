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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/flextract/plans/flextract-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flextract-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://flextract.com/security/
- group: other
  href: https://artifacts.apis.io/flextract/hosts/flextract-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flextract-hosts.yml
- group: other
  href: https://artifacts.apis.io/flextract/vendors/flextract-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flextract-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flextract.com/terms
- group: operate
  title: ''
  type: Support
  url: https://flextract.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flextract.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flextract
- group: auth
  href: https://artifacts.apis.io/flextract/security/flextract-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flextract-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flextract/security/flextract-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flextract-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flextract.com
- group: docs
  title: ''
  type: Documentation
  url: https://flextract.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://flextract.com/pricing
- group: auth
  title: ''
  type: Security
  url: https://flextract.com/security
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.flextract.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Flextract provides client data intelligence solutions for financial advisors, enabling rapid gathering and extraction of client documents. Their platform offers smart checklists, a branded portal, AI‑powered reporting, and a Chrome extension to streamline compliance and insight generation. By leveraging AI and automation, Flextract helps advisors improve efficiency, reduce manual data entry, and deliver actionable insights to their clients.
image: https://flextract.com/images/flextract_og.png
layout: provider
modified: '2026-12-16'
name: Flextract
nav: Providers
network: true
overview: 'Flextract is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Data Intelligence, Artificial Intelligence, and Automation.


  Flextract''s developer surface includes support, documentation, pricing, and 11 more developer resources.'
plans:
- name: Flextract Plans Pricing
  plan_count: 8
  slug: flextract-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 15.1
      score: 17.7
      weight: 0.15
    base: 22.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.63
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 22.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flextract Domain Security
  slug: flextract-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Flextract Trust Center
  slug: flextract-trust-center
  summary_line: SOC 2
slug: flextract
tags:
- Company
- Finance
- Data Intelligence
- Artificial Intelligence
- Automation
website: https://flextract.com
---
