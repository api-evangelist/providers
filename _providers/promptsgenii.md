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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.promptsgenii.com/en/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.promptsgenii.com/en/privacy-policy
- group: other
  href: https://artifacts.apis.io/promptsgenii/hosts/promptsgenii-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promptsgenii-hosts.yml
- group: other
  href: https://artifacts.apis.io/promptsgenii/vendors/promptsgenii-vendors.yml
  title: ''
  type: Vendors
  url: vendors/promptsgenii-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.promptsgenii.com/en/register
- group: auth
  href: https://artifacts.apis.io/promptsgenii/security/promptsgenii-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptsgenii-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://promptsgenii.com/
- group: company
  title: ''
  type: Blog
  url: https://www.promptsgenii.com/blog
- group: commercial
  href: https://artifacts.apis.io/promptsgenii/terms/promptsgenii-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/promptsgenii-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/promptsgenii/privacy/promptsgenii-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/promptsgenii-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/promptsgenii/eligibility/promptsgenii-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/promptsgenii-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/promptsgenii/data-license/promptsgenii-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/promptsgenii-data-license.yml
coverage:
  checked: '2026-10-21'
  detail: The website renders content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.promptsgenii.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: Umair Israr is a technology company focused on providing advanced AI-driven prompt generation services. The platform enables developers, content creators, and businesses to craft high-quality prompts for large language models, enhancing productivity and creativity. By offering a suite of tools, APIs, and integrations, promptsgenii helps users streamline the prompt engineering workflow, access curated prompt libraries, and leverage analytics to optimize model performance. The company aims to democratize access to sophisticated prompt engineering, supporting a wide range of applications from chatbots to content generation and data analysis.
image: https://res.cloudinary.com/ddnmquxbk/image/upload/f_auto/promptgenii_home_ml375k.png
layout: provider
modified: '2026-10-21'
name: Umair Israr
nav: Providers
network: true
overview: 'Umair Israr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Prompt Engineering, Developer Tools, and Software-as-a-Service.


  Umair Israr''s developer surface includes signup flow, engineering blog, and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.6
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/promptsgenii/promptsgenii-2026-11-03T141620.png
security:
- kind: domain-security
  name: Umair Israr Domain Security
  slug: promptsgenii-domain-security
  summary_line: TLSv1.3 · HSTS
slug: promptsgenii
tags:
- Company
- Artificial Intelligence
- Prompt Engineering
- Developer Tools
- Software-as-a-Service
website: https://promptsgenii.com/
---
