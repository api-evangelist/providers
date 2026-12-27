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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.multiverse.io
- group: company
  title: ''
  type: Blog
  url: https://www.multiverse.io/blog
- group: operate
  title: ''
  type: Support
  url: https://support.multiverse.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.multiverse.io/our-policies/privacy-policy-uk
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.multiverse.io/about/our-policies
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Multiverse-io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.multiverse.io
- group: design
  href: https://artifacts.apis.io/multiverse/lifecycle/multiverse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/multiverse-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/multiverse/security/multiverse-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/multiverse-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/multiverse/security/multiverse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/multiverse-domain-security.yml
- group: other
  href: https://artifacts.apis.io/multiverse/privacy/multiverse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/multiverse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/multiverse/compliance/multiverse-compliance.yml
  title: ''
  type: Attestations
  url: compliance/multiverse-compliance.yml
created: '2026-07-17'
description: Multiverse is a British education-technology company (founded 2016 by Euan Blair and Sophie Adelman, headquartered in London) that operates an AI-adoption and workforce-upskilling platform. It delivers apprenticeships and training programmes in AI, data, software engineering, and digital skills, pairing on-the-job learning with expert coaching so employers can close skills gaps and build future-ready teams. Backed by investors including Lightspeed Venture Partners, General Catalyst, and StepStone Group, Multiverse serves enterprise clients across the UK and US. The company exposes no public developer API; its digital surface is a marketing site, a learner/employer login, a help centre, a community hub, a blog, a service status page, and a trust centre.
image: https://cdn.prod.website-files.com/69381061fef68be00431dd04/6968e946b3685eb32fbecdff_OPEN%20GRAPH%20IMAGE.png
layout: provider
modified: '2026-07-20'
name: Multiverse
nav: Providers
network: true
overview: 'Multiverse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, Education, Apprenticeships, and Workforce Development.


  Multiverse''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 18.4
      score: 13.3
      weight: 0.15
    base: 15.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.31
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/multiverse/multiverse-2026-08-07T184438.png
security:
- kind: domain-security
  name: Multiverse Domain Security
  slug: multiverse-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Multiverse Trust Center
  slug: multiverse-trust-center
  summary_line: trust center published
slug: multiverse
tags:
- Company
- EdTech
- Education
- Apprenticeships
- Workforce Development
- Upskilling
- Artificial Intelligence
- Training
website: https://www.multiverse.io
---
