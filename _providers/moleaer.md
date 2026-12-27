---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/moleaer/plans/moleaer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moleaer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/moleaer/rate-limits/moleaer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moleaer-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.moleaer.com/press-releases
- group: company
  title: ''
  type: BlogRSS
  url: https://www.moleaer.com/press-releases/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.moleaer.com/
- group: company
  title: ''
  type: Blog
  url: https://www.moleaer.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.moleaer.com/contact/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://faq.moleaer.com/en/knowledge
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moleaer.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moleaer.com/en-us/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moleaer
- group: auth
  href: https://artifacts.apis.io/moleaer/security/moleaer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moleaer-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/moleaer/llms/moleaer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moleaer-llms.txt
- group: commercial
  href: https://artifacts.apis.io/moleaer/terms/moleaer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moleaer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moleaer/privacy/moleaer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moleaer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moleaer/eligibility/moleaer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moleaer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moleaer/ai-preferences/moleaer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moleaer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moleaer/data-license/moleaer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moleaer-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Moleaer sells nanobubble generators and pairs them with an AMI Global-built remote monitoring service whose entire surface is a login-gated ASP.NET portal — www.monitoring-moleaer.com 302s every non-login path to /login.aspx — and the company publishes no developer portal, API reference, SDK or spec anywhere on moleaer.com, faq.moleaer.com or its GitHub org (4 public repos, all internal Netlify/Notion program hubs).
  evidence:
  - status: 302
    url: https://www.monitoring-moleaer.com/api-docs
  - status: 404
    url: https://www.moleaer.com/openapi.json
  - status: 404
    url: https://www.moleaer.com/.well-known/agent-card.json
  - status: 0
    url: https://api.moleaer.com/
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: Moleaer Inc. is a Hawthorne, California nanobubble technology company that designs and manufactures nanobubble generators — Clear, Bloom, Lotus, Neo, Nexus, Trinity, Freya, Indalo, Titan and XTB, plus the NanoShield service — used to raise dissolved oxygen, act as a chemical-free oxidant, and control algae and biofilm in aquaculture, horticulture and irrigation water, lakes and ponds, wastewater treatment, food and beverage, car washes, mining, and oil and gas. Its only digital surface is a customer-only remote monitoring service, launched in 2020 with industrial IoT provider AMI Global, that reports equipment status and water-quality readings (DO, pH, ORP, temperature, conductivity) into a login-gated portal at www.monitoring-moleaer.com. Moleaer publishes no public API, SDK, developer portal or machine-readable specification; equipment-level integration is offered through industrial control protocols (SCADA/Modbus/EtherNet-IP) on the generators themselves, not through a web
  API.
image: https://www.moleaer.com/hubfs/Logo-2.png
layout: provider
modified: '2026-10-06'
name: Moleaer
nav: Providers
network: true
overview: 'Moleaer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nanobubbles, Water Treatment, Water Quality, and Aquaculture.


  Moleaer''s developer surface includes engineering blog, support, and 16 more developer resources.'
plans:
- name: Moleaer Plans Pricing
  plan_count: 0
  slug: moleaer-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Moleaer Rate Limits
  slug: moleaer-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.6
  provenance: null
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
screenshot: https://apis.io/screenshots/moleaer/moleaer-2026-09-02T150652.png
security:
- kind: domain-security
  name: Moleaer Domain Security
  slug: moleaer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moleaer
tags:
- Company
- Nanobubbles
- Water Treatment
- Water Quality
- Aquaculture
- Agriculture
- Wastewater
- Industrial Equipment
- Remote Monitoring
- IoT
- Manufacturing
website: https://www.moleaer.com/
---
