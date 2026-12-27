---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: API for LabArchives electronic lab notebook platform
  name: LabArchives API
  slug: labarchives-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/labarchives/plans/labarchives-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/labarchives-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.labarchives.com/security-compliance
- group: agent
  href: https://artifacts.apis.io/labarchives/llms/labarchives-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/labarchives-llms.txt
- group: other
  href: https://artifacts.apis.io/labarchives/hosts/labarchives-hosts.yml
  title: ''
  type: Hosts
  url: hosts/labarchives-hosts.yml
- group: other
  href: https://artifacts.apis.io/labarchives/vendors/labarchives-vendors.yml
  title: ''
  type: Vendors
  url: vendors/labarchives-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.labarchives.com/terms-of-use
- group: commercial
  title: ''
  type: Pricing
  url: https://www.labarchives.com/pricing
- group: start
  title: ''
  type: Login
  url: https://mynotebook.labarchives.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.labarchives.com/blog
- group: auth
  href: https://artifacts.apis.io/labarchives/security/labarchives-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/labarchives-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/labarchives/security/labarchives-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/labarchives-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.labarchives.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.labarchives.com/hc/en-us
- group: other
  href: https://artifacts.apis.io/labarchives/compliance/labarchives-compliance.yml
  title: ''
  type: Attestations
  url: compliance/labarchives-compliance.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://help.labarchives.com/mcp
  - status: 200
    url: https://www.labarchives.com
  reason: no-developer-program
  state: none
created: '2026-10-12'
description: LabArchives provides a modern electronic lab notebook (ELN) platform that helps researchers record, organize, search, and share scientific data. It offers solutions for research, inventory management, scheduling, government compliance, education, and startups, integrating with tools like SnapGene, GraphPad Prism, Geneious, and Microsoft. The service emphasizes data security, compliance, and collaborative workflows for labs of all sizes.
image: https://cdn.labarchives.com/assets/22.5.0/assets/images/dotmatics/lab-archives/meta/preview-labrchives-dotmatics.png
layout: provider
modified: '2026-10-12'
name: LabArchives
nav: Providers
network: true
overview: 'LabArchives is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ELN, Data Management, Research, and Collaboration.


  LabArchives'' developer surface includes pricing, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: LabArchives Plans Pricing
  plan_count: 10
  slug: labarchives-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 22.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.28
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 22.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/labarchives/labarchives-2026-11-03T134616.png
security:
- kind: domain-security
  name: LabArchives Domain Security
  slug: labarchives-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LabArchives Trust Center
  slug: labarchives-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP, GDPR
slug: labarchives
tags:
- Company
- ELN
- Data Management
- Research
- Collaboration
website: https://www.labarchives.com
---
