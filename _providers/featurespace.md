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
api_count: 1
apis:
- description: Featurespace provides a gated developer portal for its ARIC Risk Hub API; access requires authentication.
  name: Featurespace API
  slug: featurespace-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/featurespace/security/featurespace-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/featurespace-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/featurespace/hosts/featurespace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/featurespace-hosts.yml
- group: build
  href: https://artifacts.apis.io/featurespace/integrations/featurespace-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/featurespace-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/featurespace/vendors/featurespace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/featurespace-vendors.yml
- group: auth
  href: https://artifacts.apis.io/featurespace/security/featurespace-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/featurespace-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/featurespace/security/featurespace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/featurespace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.featurespace.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.featurespace.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.featurespace.com/
- group: other
  title: ARIC Risk Hub
  type: ProductPage
  url: https://www.featurespace.com/aric-risk-hub
- group: other
  title: ''
  type: KnowledgeHub
  url: https://www.featurespace.com/knowledge-hub
- group: company
  title: ''
  type: Blog
  url: https://www.featurespace.com/newsroom
- group: start
  title: ''
  type: SignUp
  url: https://business.featurespace.com/request-a-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.featurespace.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.featurespace.com/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Featurespace
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/featurespace
coverage:
  checked: '2026-12-13'
  detail: Documentation portal requires login to access API details.
  evidence:
  - status: 200
    url: https://docs.featurespace.com/auth/login/?redirect=%2F
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Featurespace is an enterprise financial-crime prevention company founded in 2008 out of the University of Cambridge and acquired by Visa (announced September 2024). Its flagship ARIC Risk Hub applies Adaptive Behavioral Analytics and Automated Deep Behavioral Networks to risk-score events in real time, detecting payment fraud, scams, and money laundering while reducing false positives for banks, payment processors, merchant acquirers, insurers, and gaming operators. The platform processes 100bn+ events per year across 180+ countries. Featurespace does not publish a public, unauthenticated developer API; its ARIC documentation portal and mobile SDKs are gated behind customer access.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/featurespace.png
layout: provider
modified: '2026-07-19'
name: Featurespace
nav: Providers
network: true
overview: 'Featurespace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fraud Prevention, Financial Crime, AML, Behavioral Analytics, and Risk Scoring.


  Featurespace''s developer surface includes documentation, engineering blog, signup flow, and 14 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 19.5
      score: 14.3
      weight: 0.15
    base: 10.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.09
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/featurespace/featurespace-2026-07-25T214316.png
security:
- kind: domain-security
  name: Featurespace Domain Security
  slug: featurespace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Featurespace Vulnerability Disclosure
  slug: featurespace-vulnerability-disclosure
  summary_line: no policy recorded
slug: featurespace
tags:
- Fraud Prevention
- Financial Crime
- AML
- Behavioral Analytics
- Risk Scoring
- Machine Learning
- Payments
- Company
website: https://www.featurespace.com/
---
