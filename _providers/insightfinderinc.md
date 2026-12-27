---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for InsightFinder AI observability platform
  name: InsightFinder API
  slug: insightfinder-api
- description: InsightFinder API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: InsightFinder API
  slug: insightfinderinc-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/insightfinderinc/plans/insightfinderinc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/insightfinderinc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/insightfinderinc/rules/insightfinderinc-rules.yml
  title: ''
  type: Spectral
  url: rules/insightfinderinc-rules.yml
- group: design
  href: https://artifacts.apis.io/insightfinderinc/vocabulary/insightfinderinc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/insightfinderinc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/insightfinderinc/conformance/insightfinderinc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insightfinderinc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/insightfinderinc/llms/insightfinderinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insightfinderinc-llms.txt
- group: other
  href: https://artifacts.apis.io/insightfinderinc/hosts/insightfinderinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insightfinderinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/insightfinderinc/vendors/insightfinderinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insightfinderinc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insightfinder.com/terms-of-use/
- group: auth
  title: ''
  type: Security
  url: https://insightfinder.com/company/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insightfinder.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://insightfinder.com/company/team/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/insightfinder
- group: company
  title: ''
  type: Blog
  url: https://insightfinder.com/blog/
- group: auth
  href: https://artifacts.apis.io/insightfinderinc/security/insightfinderinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insightfinderinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insightfinder.com
coverage:
  checked: '2026-12-04'
  detail: Documentation pages are HTML without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://insightfinder.com/products/aio-docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: InsightFinder provides AI‑driven reliability platforms that predict and prevent incidents across AI models, applications and infrastructure. Leveraging patented unsupervised machine learning, the company offers AI Reliability, IT Reliability and the ARI predictive AI SRE agent to automatically detect anomalies, diagnose root causes and execute automated remediation, helping enterprises reduce downtime, operational costs and improve service quality.
image: https://insightfinder.com/wp-content/uploads/2020/05/InsightFinder-Logo.jpg
layout: provider
modified: '2026-12-04'
name: InsightFinder
nav: Providers
network: true
overview: 'InsightFinder is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Reliability, Observability, Predictive Analytics, and SRE.


  The InsightFinder catalog on APIs.io includes 1 Spectral governance ruleset.


  InsightFinder''s developer surface includes engineering blog and 14 more developer resources.'
plans:
- name: InsightFinder Plans Pricing
  plan_count: 4
  slug: insightfinderinc-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: InsightFinder API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: insightfinderinc-rules
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 22.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.26
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 23.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insightfinderinc/insightfinderinc-2026-12-08T220727.png
security:
- kind: domain-security
  name: InsightFinder Domain Security
  slug: insightfinderinc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: insightfinderinc
tags:
- Artificial Intelligence
- Reliability
- Observability
- Predictive Analytics
- SRE
website: https://insightfinder.com
---
