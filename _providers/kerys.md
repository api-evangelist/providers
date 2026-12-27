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
- group: company
  title: ''
  type: Website
  url: https://www.kerys.software/
- group: company
  title: ''
  type: Blog
  url: https://www.kerys.software/blog
- group: operate
  title: ''
  type: Support
  url: https://www.kerys.software/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kerys.software/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kerys.software/policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kerys-software
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@KERYSSoftware
- group: agent
  href: https://artifacts.apis.io/kerys/llms/kerys-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kerys-llms.txt
- group: auth
  href: https://artifacts.apis.io/kerys/security/kerys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kerys-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kerys/terms/kerys-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kerys-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kerys/privacy/kerys-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kerys-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/kerys/data-license/kerys-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kerys-data-license.yml
created: '2026-07-17'
description: Kerys Software is a European (Palaiseau, France) cybersecurity company behind YS::Desktop, a Type 1 hypervisor that runs multiple fully isolated environments on a single workstation. By preallocating dedicated CPU cores to the hypervisor versus VM workloads and adding hypervisor-level encryption, YS::Desktop closes VM escape and cross-VM attack vectors while sustaining roughly 92% native performance. It replaces dedicated admin machines, air-gapped OT laptops, and traditional VDI for regulated organizations in aerospace and defense, energy, finance, construction, and the public sector, with a mandatory Security Domain model (no unmanaged VMs) administered through the YAC console. The company positions around NIS2, IEC 62443, and ANSSI multi-environment workstation guidance and sells 100% through resellers. Kerys does not publish a public developer API, developer portal, SDKs, or pricing; it was surfaced as a Seedcamp portfolio company and enriched here from its public site.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kerys.png
layout: provider
modified: '2026-07-19'
name: Kerys
nav: Providers
network: true
overview: 'Kerys is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Virtualization, Type 1 Hypervisor, and Endpoint Security.


  Kerys'' developer surface includes engineering blog, support, YouTube channel, and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kerys/kerys-2026-07-25T223633.png
security:
- kind: domain-security
  name: Kerys Domain Security
  slug: kerys-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kerys
tags:
- Company
- Cybersecurity
- Virtualization
- Type 1 Hypervisor
- Endpoint Security
- Secure Workstation
- OT Security
- Compliance
- France
website: https://www.kerys.software/
---
