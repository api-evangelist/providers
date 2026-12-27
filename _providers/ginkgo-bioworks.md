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
  url: https://www.ginkgo.bio/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ginkgobioworks
- group: company
  title: News & Press
  type: Blog
  url: https://www.ginkgo.bio/resources/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ginkgo.bio/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ginkgo.bio/general-terms-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ginkgo-bioworks
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.ginkgobioworks.com/
- group: auth
  href: https://artifacts.apis.io/ginkgo-bioworks/security/ginkgo-bioworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ginkgo-bioworks-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ginkgo-bioworks/terms/ginkgo-bioworks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ginkgo-bioworks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ginkgo-bioworks/privacy/ginkgo-bioworks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ginkgo-bioworks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ginkgo-bioworks/eligibility/ginkgo-bioworks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ginkgo-bioworks-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ginkgo-bioworks/data-license/ginkgo-bioworks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ginkgo-bioworks-data-license.yml
created: '2026-07-17'
description: 'Ginkgo Bioworks is a synthetic biology company founded in 2008 and headquartered in Boston, Massachusetts, that builds a horizontal platform for programming biology. Through autonomous laboratories, foundry services, and AI-powered tools, Ginkgo automates the design-build-test cycle of biological engineering for customers across biopharma, agriculture, industrial biotech, and biosecurity. Its offerings include Build-Your-Own-Lab automation hardware and software, a remotely accessible Cloud Lab, Ginkgo Datapoints screening and data services, Foundry cell-engineering services, and the Catalyst autonomous lab agent. Ginkgo Bioworks (NYSE: DNA) does not currently publish a public self-service developer API; this profile tracks the company''s identity and web properties in the API Evangelist network.'
image: https://avatars.githubusercontent.com/u/919562?v=4
layout: provider
modified: '2026-07-19'
name: Ginkgo Bioworks
nav: Providers
network: true
overview: 'Ginkgo Bioworks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Synthetic Biology, Biotechnology, Cell Programming, and Lab Automation.


  Ginkgo Bioworks'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 11.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.49
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ginkgo-bioworks/ginkgo-bioworks-2026-07-25T215829.png
security:
- kind: domain-security
  name: Ginkgo Bioworks Domain Security
  slug: ginkgo-bioworks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ginkgo-bioworks
tags:
- Company
- Synthetic Biology
- Biotechnology
- Cell Programming
- Lab Automation
- Bioengineering
- Life Sciences
- Foundry
website: https://www.ginkgo.bio/
---
