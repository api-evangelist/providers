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
- group: agent
  href: https://artifacts.apis.io/llm/llms/llm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/llm-llms.txt
- group: other
  href: https://artifacts.apis.io/llm/hosts/llm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/llm-hosts.yml
- group: other
  href: https://artifacts.apis.io/llm/vendors/llm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/llm-vendors.yml
- group: build
  href: https://artifacts.apis.io/llm/packages/llm-packages.yml
  title: ''
  type: SDKs
  url: packages/llm-packages.yml
- group: build
  href: https://artifacts.apis.io/llm/packages/llm-packages.yml
  title: ''
  type: Packages
  url: packages/llm-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://llm.co/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://llm.co/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://llm.co/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://llm.co/team/nate-nead
- group: auth
  href: https://artifacts.apis.io/llm/security/llm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://llm.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://llm.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://llm.co/blog
- group: company
  title: ''
  type: About
  url: https://llm.co/about
- group: operate
  title: ''
  type: Contact
  url: https://llm.co/contact
- group: commercial
  href: https://artifacts.apis.io/llm/terms/llm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/llm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/llm/privacy/llm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/llm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/llm/eligibility/llm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/llm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/llm/ai-preferences/llm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/llm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/llm/data-license/llm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/llm-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://llm.co/
  reason: no-developer-program
  state: none
created: '2026-10-18'
description: LLM.co provides private large language model (LLM) solutions and custom AI development for enterprises. They build on‑premise, private‑cloud or air‑gapped deployments, ensuring data never leaves the customer’s environment. Services include AI agents, knowledge search, fine‑tuning, integrations, and industry‑specific solutions for legal, healthcare, finance, government, manufacturing, insurance, energy, and professional services.
image: https://llm.co/opengraph-image?721108aa41da5337
layout: provider
modified: '2026-10-18'
name: LLM.co
nav: Providers
network: true
overview: 'LLM.co is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Private-LLM, Enterprise, and Custom Development.


  LLM.co''s developer surface includes support, pricing, engineering blog, and 17 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 16.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.51
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/llm/llm-2026-11-03T134959.png
security:
- kind: domain-security
  name: LLM.co Domain Security
  slug: llm-domain-security
  summary_line: TLSv1.3 · DMARC
slug: llm
tags:
- Company
- Artificial Intelligence
- Private-LLM
- Enterprise
- Custom Development
website: https://llm.co/
---
