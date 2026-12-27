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
- group: auth
  href: https://artifacts.apis.io/iceotope/security/iceotope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iceotope-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iceotope.com/
- group: company
  title: ''
  type: Blog
  url: https://www.iceotope.com/company/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Iceotope
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iceotope.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iceotope.com/terms-and-conditions
- group: operate
  title: ''
  type: Contact
  url: https://www.iceotope.com/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.iceotope.com/technology/faq
- group: agent
  href: https://artifacts.apis.io/iceotope/llms/iceotope-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iceotope-llms.txt
- group: commercial
  href: https://artifacts.apis.io/iceotope/terms/iceotope-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iceotope-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iceotope/privacy/iceotope-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iceotope-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/iceotope/eligibility/iceotope-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/iceotope-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/iceotope/ai-preferences/iceotope-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/iceotope-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/iceotope/data-license/iceotope-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/iceotope-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: Iceotope sells precision liquid-cooling hardware (KUL BOX and KUL AI chassis) and licenses thermal IP through OEM/ODM partners, so there is nothing to expose as an API - its Webflow site has no developer, docs or api path in its 108-URL sitemap, api./developer./docs. iceotope.com do not resolve, and its GitHub org holds only two 2019 forks of OpenBMC and a Xilinx firmware builder.
  evidence:
  - status: 404
    url: https://www.iceotope.com/developers
  - status: 404
    url: https://www.iceotope.com/openapi.json
  - status: 404
    url: https://www.iceotope.com/.well-known/api-catalog
  - status: 200
    url: https://api.github.com/orgs/Iceotope/repos
  - status: 200
    url: https://www.iceotope.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-22'
description: 'Iceotope Technologies is a Sheffield, UK precision liquid cooling company founded in 2005 as a research-driven "green computing" venture, now supplying chassis-level liquid cooling for AI, HPC, data center and edge infrastructure. Its "direct to everything" single-phase immersion approach removes heat from every component rather than the processor alone, and ships as two product lines: KUL BOX for near-edge AI and HPC deployments, and KUL AI liquid-cooled server chassis for high-density rack environments. The company licenses its thermal IP (228 patents granted, allowed and pending) and works through OEM/ODM partnerships with vendors including HPE, Intel and nVent. Iceotope is a hardware and thermal-engineering business: it publishes no developer program, no public API, and no machine-readable API contract on any host it controls.'
image: https://cdn.prod.website-files.com/697467ed5b822a913931bc4b/699ab949d1369217910f1b93_Iceotope%20Open%20Graph%20Image.jpg
layout: provider
modified: '2026-08-22'
name: Iceotope
nav: Providers
network: true
overview: 'Iceotope is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, Liquid Cooling, Thermal Management, and Infrastructure.


  Iceotope''s developer surface includes engineering blog, FAQ, and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.2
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
screenshot: https://apis.io/screenshots/iceotope/iceotope-2026-09-02T145840.png
security:
- kind: domain-security
  name: Iceotope Domain Security
  slug: iceotope-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iceotope
tags:
- Company
- Data Center
- Liquid Cooling
- Thermal Management
- Infrastructure
- Edge Computing
- High Performance Computing
- Sustainability
- Hardware
website: https://www.iceotope.com/
---
