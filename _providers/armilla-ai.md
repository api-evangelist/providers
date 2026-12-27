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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/armilla-ai/llms/armilla-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/armilla-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/armilla-ai/hosts/armilla-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/armilla-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/armilla-ai/vendors/armilla-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/armilla-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/armilla-ai/security/armilla-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/armilla-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.armilla.ai/
- group: start
  title: ''
  type: Portal
  url: https://ai-risk-portal.armilla.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.armilla.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.armilla.ai/press
- group: company
  title: ''
  type: About
  url: https://www.armilla.ai/company
- group: operate
  title: ''
  type: Support
  url: https://www.armilla.ai/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.armilla.ai/careers
- group: auth
  title: ''
  type: Security
  url: https://www.armilla.ai/security-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.armilla.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.armilla.ai/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/armilla-ai
created: '2026-12-09'
description: Armilla AI provides purpose-built, affirmative AI liability insurance for companies that build and deploy AI, from predictive models to generative AI and agents. Its standalone policy covers AI model error, AI model output claims, AI agent mistakes, non-breach privacy and data leakage, AI property damage and AI regulatory violations (including under the Colorado AI Act and EU AI Act). Armilla Insurance Services is a Lloyd's Coverholder and MGA, and it runs an AI Risk Hub portal for brokers with an AI litigation database. Backed by Y Combinator. No public developer API, documentation or API reference was found on its site.
image: https://cdn.prod.website-files.com/65e15cf052fdefda5f7d51c3/67ffaf0af1ea667d17180636_Open%20Graph%20Image_Armilla%20Logo.png
layout: provider
modified: '2026-12-09'
name: Armilla AI
nav: Providers
network: true
overview: 'Armilla AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Insurance, AI Liability Insurance, and AI Risk Management.


  Armilla AI''s developer surface includes developer portal, engineering blog, support, and 12 more developer resources.'
plans:
- name: Armilla AI Plans Pricing
  plan_count: 0
  slug: armilla-ai-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 16.6
      score: 13.3
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Armilla AI Domain Security
  slug: armilla-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: armilla-ai
tags:
- Company
- Artificial Intelligence
- Insurance
- AI Liability Insurance
- AI Risk Management
- Insurtech
website: https://www.armilla.ai/
---
