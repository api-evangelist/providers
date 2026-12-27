---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mili/plans/mili-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mili-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getmili.ai/security
- group: auth
  href: https://artifacts.apis.io/mili/authentication/mili-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mili-authentication.yml
- group: agent
  href: https://artifacts.apis.io/mili/llms/mili-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mili-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmili.ai/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://getmili.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getmili.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://getmili.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://getmili.ai/newsroom/mili-joins-tampa-bay-wave-fintechx-accelerator
- group: company
  title: ''
  type: Blog
  url: https://getmili.ai/blog/safe-withdrawal-rates-2027
- group: start
  title: ''
  type: GettingStarted
  url: https://help.getmili.ai/articles/8349480910-download-and-setup-of-mili
- group: docs
  title: ''
  type: Documentation
  url: https://help.getmili.ai/
- group: auth
  href: https://artifacts.apis.io/mili/security/mili-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mili-trust-center.yml
- group: other
  href: https://artifacts.apis.io/mili/hosts/mili-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mili-hosts.yml
- group: other
  href: https://artifacts.apis.io/mili/vendors/mili-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mili-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mili/security/mili-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mili-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmili.ai
coverage:
  checked: '2026-12-23'
  detail: Provider documentation pages exist but no machine‑readable API contract was found.
  evidence:
  - status: 404
    url: https://api.getmili.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Mili provides AI agents tailored for wealth advisors and advice firms, automating meetings, scheduling, data management, onboarding, compliance, and digital marketing. Their platform eliminates busy work with purpose-built agents that integrate with CRM systems, generate real-time meeting intelligence, and support client onboarding. Recognized with awards such as People’s Choice Award at WealthManagement EDGE 2025 and top rankings in AI note‑taking surveys, Mili aims to enhance productivity and compliance in financial services.
image: https://getmili.ai/assets/cdn.prod.website-files.com/683d97c159ae34926d93f118/6849a8de5042e7eca4769d7e_Open-Graph-Image.jpg
layout: provider
modified: '2026-12-16'
name: Mili
nav: Providers
network: true
overview: 'Mili is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Wealth Advisor, Automation, and Fintech.


  Mili''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: Mili Plans Pricing
  plan_count: 8
  slug: mili-plans-pricing
random_paper: 27
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 26.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 27.1
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 1.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mili Authentication
  slug: mili-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mili Domain Security
  slug: mili-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mili Trust Center
  slug: mili-trust-center
  summary_line: SOC 2, ISO 27001
slug: mili
tags:
- Company
- Artificial Intelligence
- Wealth Advisor
- Automation
- Fintech
website: https://getmili.ai
---
