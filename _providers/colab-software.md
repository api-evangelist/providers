---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: CoLab Enterprise API provides REST endpoints for integration with PLM/PDM and engineering systems, gated behind a waitlist.
  name: Enterprise API
  slug: enterprise-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/colab-software/well-known/colab-software-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/colab-software-help-security.txt
- group: agent
  href: https://artifacts.apis.io/colab-software/well-known/colab-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/colab-software-well-known.yml
- group: other
  href: https://artifacts.apis.io/colab-software/hosts/colab-software-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/colab-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/colab-software/vendors/colab-software-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/colab-software-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.colabsoftware.com/en/
- group: company
  title: ''
  type: Newsroom
  url: https://www.colabsoftware.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://help.colabsoftware.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/colabsoftware
- group: company
  title: ''
  type: Website
  url: https://www.colabsoftware.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.colabsoftware.com/integrations/api
- group: company
  title: ''
  type: Blog
  url: https://www.colabsoftware.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.colabsoftware.com
- group: start
  title: ''
  type: Login
  url: https://app.colabsoftware.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.colabsoftware.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.colabsoftware.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.colabsoftware.com/security
- group: auth
  href: https://artifacts.apis.io/colab-software/security/colab-software-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/colab-software-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/colab-software/security/colab-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/colab-software-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/colab-software/terms/colab-software-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/colab-software-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/colab-software/privacy/colab-software-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/colab-software-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/colab-software/compliance/colab-software-compliance.yml
  title: ''
  type: Attestations
  url: compliance/colab-software-compliance.yml
- group: other
  href: https://artifacts.apis.io/colab-software/eligibility/colab-software-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/colab-software-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/colab-software/data-license/colab-software-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/colab-software-data-license.yml
coverage:
  detail: Enterprise API access is gated behind a waitlist requiring approval.
  evidence:
  - status: 200
    url: https://www.colabsoftware.com/integrations/api
  reason: auth-required
  state: gated
created: '2026-07-17'
description: CoLab is an AI-powered design review platform for engineering and product-development teams. It pairs collaborative CAD viewing with AI peer checking and automated lessons-learned capture so distributed teams can run faster virtual design reviews, surface issues earlier, and turn expert engineering knowledge into faster, better-documented decisions. CoLab also publishes a REST-based Enterprise API (50+ endpoints) for two-way integration with PLM/PDM and other engineering systems — provisioning workspaces, users, and roles, importing files and feedback, and extracting review activity — with audit logging on every action. Enterprise API access is currently gated behind a waitlist. CoLab operates under SOC 2 Type 2, ISO 27001/27017/27018, TISAX, and FedRAMP High.
image: https://cdn.prod.website-files.com/5e4d9854e6dad067f4b514b3/6902ba3bd341fb86999245f0_Opengraph.png
layout: provider
modified: '2026-07-18'
name: CoLab Software
nav: Providers
network: true
overview: 'CoLab Software is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design Review, Engineering Collaboration, CAD, and Product Development.


  CoLab Software''s developer surface includes support, documentation, API reference, engineering blog, signup flow, and 18 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 24.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.21
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 52.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 76.8
    operational_transparency: 14.3
  previous_composite: 26.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/colab-software/colab-software-2026-07-25T210040.png
security:
- kind: domain-security
  name: CoLab Software Domain Security
  slug: colab-software-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: CoLab Software Trust Center
  slug: colab-software-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP
slug: colab-software
tags:
- Company
- Design Review
- Engineering Collaboration
- CAD
- Product Development
- Artificial Intelligence
- PLM
- Manufacturing
website: https://www.colabsoftware.com/
---
