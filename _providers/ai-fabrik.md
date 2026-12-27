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
- group: other
  href: https://artifacts.apis.io/ai-fabrik/hosts/ai-fabrik-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ai-fabrik-hosts.yml
- group: other
  href: https://artifacts.apis.io/ai-fabrik/vendors/ai-fabrik-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ai-fabrik-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/ai-fabrik/plans/ai-fabrik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ai-fabrik-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ai-fabrik/rate-limits/ai-fabrik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ai-fabrik-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://aifabrik.com
- group: company
  title: ''
  type: Blog
  url: https://aifabrik.com/insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://aifabrik.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://aifabrik.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://aifabrik.com/job-openings/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aifabrik.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aifabrik.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aifabrik/
- group: auth
  href: https://artifacts.apis.io/ai-fabrik/security/ai-fabrik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-fabrik-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ai-fabrik/llms/ai-fabrik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-fabrik-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ai-fabrik/terms/ai-fabrik-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ai-fabrik-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ai-fabrik/privacy/ai-fabrik-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ai-fabrik-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ai-fabrik/eligibility/ai-fabrik-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ai-fabrik-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ai-fabrik/ai-preferences/ai-fabrik-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ai-fabrik-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ai-fabrik/data-license/ai-fabrik-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ai-fabrik-data-license.yml
coverage:
  checked: '2026-08-10'
  detail: AI Fabrik is a pre-launch edge-inference infrastructure company whose entire public surface is a ten-page WordPress marketing site — /docs, /developers, /api and /pricing all return 404, no api./docs./developer./app./console. subdomain resolves in DNS, and the only intake is a contact form, with the first of five production sites not due online until July 2026.
  evidence:
  - status: 404
    url: https://aifabrik.com/developers
  - status: 404
    url: https://aifabrik.com/docs
  - status: 404
    url: https://aifabrik.com/pricing
  - status: 404
    url: https://aifabrik.com/llms.txt
  - status: 404
    url: https://aifabrik.com/.well-known/agent-card.json
  - status: 200
    url: https://aifabrik.com/page-sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: AI Fabrik is an infrastructure company building an edge inference delivery network for high-performance AI tokens. Incubated within Gruve and led by founder Tarun Raisoni alongside Swati Deshpande and Tanuj Mohan, the company has deconstructed the traditional data center model and rebuilt every layer for real-time AI, delivering distributed inference close to users and cloud providers with sub-20ms latency, cost efficiency, and built-in compliance. AI Fabrik is deploying five initial production sites with 6,000+ B300 GPUs launching in 2026, backed by Mayfield, Xora (Temasek), Acclimate Ventures, and Cisco Investments.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ai-fabrik.png
layout: provider
modified: '2026-08-10'
name: Ai Fabrik
nav: Providers
network: true
overview: 'Ai Fabrik is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Inference, Infrastructure, and Edge Computing.


  Ai Fabrik''s developer surface includes engineering blog, support, and 17 more developer resources.'
plans:
- name: Ai Fabrik Plans Pricing
  plan_count: 0
  slug: ai-fabrik-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Ai Fabrik Rate Limits
  slug: ai-fabrik-rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.48
  coverage:
    artifact_dirs: 22
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-fabrik/ai-fabrik-2026-07-25T195336.png
security:
- kind: domain-security
  name: Ai Fabrik Domain Security
  slug: ai-fabrik-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ai-fabrik
tags:
- Company
- Artificial Intelligence
- Inference
- Infrastructure
- Edge Computing
- GPU
- Data Center
- Real-Time AI
website: https://aifabrik.com
---
