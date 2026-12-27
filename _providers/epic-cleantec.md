---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/epic-cleantec/security/epic-cleantec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epic-cleantec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epiccleantec.com/
- group: company
  title: ''
  type: About
  url: https://epiccleantec.com/about
- group: company
  title: ''
  type: Blog
  url: https://epiccleantec.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://epiccleantec.com/feed
- group: operate
  title: ''
  type: Support
  url: https://epiccleantec.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://epiccleantec.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://epiccleantec.com/privacy-policy
- group: company
  title: ''
  type: Newsletter
  url: https://epiccleantec.com/newsletter
- group: company
  title: ''
  type: Careers
  url: https://epiccleantec.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/epiccleantec/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/EpicCleantec
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@epiccleantec
- group: agent
  href: https://artifacts.apis.io/epic-cleantec/llms/epic-cleantec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epic-cleantec-llms.txt
- group: commercial
  href: https://artifacts.apis.io/epic-cleantec/plans/epic-cleantec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epic-cleantec-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/epic-cleantec/terms/epic-cleantec-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/epic-cleantec-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/epic-cleantec/privacy/epic-cleantec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/epic-cleantec-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/epic-cleantec/eligibility/epic-cleantec-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/epic-cleantec-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/epic-cleantec/ai-preferences/epic-cleantec-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/epic-cleantec-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/epic-cleantec/data-license/epic-cleantec-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/epic-cleantec-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Epic Cleantec ships a cloud-connected Eco-Insights reporting dashboard with every OneWater system, but that dashboard is an end-user product for building owners — the marketing site is the company's only public host, no api./app./portal./docs./developer subdomain resolves (all NXDOMAIN), and every OpenAPI, GraphQL, MCP, agent-card and /.well-known/ path probed on epiccleantec.com returned 404.
  evidence:
  - status: 404
    url: https://epiccleantec.com/openapi.json
  - status: 404
    url: https://epiccleantec.com/.well-known/agent-card.json
  - status: 404
    url: https://epiccleantec.com/llms.txt
  - status: 200
    url: https://epiccleantec.com/solutions/technology
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: Epic Cleantec is a San Francisco based water technology company that designs, builds and operates onsite water reuse systems for buildings. Its OneWater and OneWater Rain systems collect, treat and recycle a building's greywater, blackwater, rainwater and condensate onsite — recovering up to 95% of wastewater for non-potable uses such as toilet flushing, irrigation, cooling towers and laundry — alongside wastewater heat recovery and a soil amendment product line. The technology grew out of work on the Bill and Melinda Gates Foundation Reinvent the Toilet Challenge and is deployed in multifamily, commercial office, hospitality, stadium, data center, higher education and community-scale developments across North America. Systems ship with PLC/SCADA control and a cloud-connected Eco-Insights reporting dashboard for remote monitoring, alarms and utility savings reporting, but Epic Cleantec publishes no public developer program, API documentation or machine-readable API contract;
  the data surface is delivered to building owners and operators as a hosted dashboard rather than as a public API.
image: https://epiccleantec.com/wp-content/uploads/Epic_Cleantec_Logo_Stacked_Color-6.jpg
layout: provider
modified: '2026-08-12'
name: Epic CleanTec
nav: Providers
network: true
overview: 'Epic CleanTec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water, Water Reuse, Wastewater, and Cleantech.


  Epic CleanTec''s developer surface includes engineering blog, support, YouTube channel, and 17 more developer resources.'
plans:
- name: Epic CleanTec Plans Pricing
  plan_count: 0
  slug: epic-cleantec-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
  coverage:
    artifact_dirs: 13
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
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/epic-cleantec/epic-cleantec-2026-09-02T145410.png
security:
- kind: domain-security
  name: Epic CleanTec Domain Security
  slug: epic-cleantec-domain-security
  summary_line: TLSv1.3 · DMARC
slug: epic-cleantec
tags:
- Company
- Water
- Water Reuse
- Wastewater
- Cleantech
- Sustainability
- Buildings
- Real Estate
- Climate Tech
- IoT
website: https://epiccleantec.com/
---
