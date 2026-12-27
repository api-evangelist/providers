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
  href: https://artifacts.apis.io/neye-systems/security/neye-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neye-systems-domain-security.yml
- group: build
  href: https://artifacts.apis.io/neye-systems/packages/neye-systems-packages.yml
  title: ''
  type: Packages
  url: packages/neye-systems-packages.yml
- group: agent
  href: https://artifacts.apis.io/neye-systems/llms/neye-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neye-systems-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.neye.ai/
- group: company
  title: ''
  type: About
  url: https://www.neye.ai/about-us
- group: company
  title: ''
  type: Press
  url: https://www.neye.ai/press-release
- group: company
  title: ''
  type: Investors
  url: https://www.neye.ai/our-investors
- group: company
  title: ''
  type: Careers
  url: https://www.neye.ai/join-us
- group: operate
  title: ''
  type: Contact
  url: https://www.neye.ai/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neye.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neye.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/neye-systems/terms/neye-systems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neye-systems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neye-systems/privacy/neye-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neye-systems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/neye-systems/eligibility/neye-systems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/neye-systems-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/neye-systems/data-license/neye-systems-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/neye-systems-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: nEye ships an optical circuit switch ASIC, not software — its entire public surface is an eight-page Webflow marketing site (www.neye.ai) whose sitemap lists only home, about, investors, careers, contact, press and legal pages, with no developer, docs or API route anywhere, and every /openapi.json, /graphql, /llms.txt and /.well-known/* probe returning a real 404.
  evidence:
  - status: 200
    url: https://www.neye.ai/sitemap.xml
  - status: 404
    url: https://www.neye.ai/openapi.json
  - status: 404
    url: https://www.neye.ai/.well-known/agent-card.json
  - status: 200
    url: https://www.neyesystems.com/zzz-does-not-exist-9182
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'nEye (nEye.ai, formerly nEye Systems) is a silicon photonics company in Santa Clara and Emeryville, California building an optical circuit switch on a chip — a programmable photonic integrated circuit that combines silicon photonics, MEMS and CMOS to switch light directly between GPUs, CPUs and memory inside AI and high-performance computing data centers, marketed as the SuperSwitch. The company was spun out of University of California, Berkeley research by co-founder and chief scientist Ming C. Wu and is led by CEO Ashish Vengsarkar. It raised an $80M Series C led by Sutter Hill Ventures in April 2026, bringing total funding to $152M with participation from CapitalG, M12 and Socratic Partners, and it participates in the Open Compute Project Open OCS effort alongside Google, NVIDIA and Microsoft. nEye is a semiconductor and optical hardware company: as of this profile it publishes no developer program, API, SDK, webhook surface or machine-readable contract of any kind, and
  its entire public surface is a seven-page marketing site.'
image: https://cdn.prod.website-files.com/68e49740aa56011f2ac8b755/68ea44cf079b8a74058011bf_neye.png
layout: provider
modified: '2026-08-26'
name: nEye Systems
nav: Providers
network: true
overview: nEye Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Silicon Photonics, Optical Networking, and Data Center Infrastructure.
random_paper: 30
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neye-systems/neye-systems-2026-09-02T150752.png
security:
- kind: domain-security
  name: nEye Systems Domain Security
  slug: neye-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neye-systems
tags:
- Company
- Semiconductors
- Silicon Photonics
- Optical Networking
- Data Center Infrastructure
- Artificial Intelligence
- Networking Hardware
- Interconnect
website: https://www.neye.ai/
---
