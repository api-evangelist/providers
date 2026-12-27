---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Cloudidr Agentic Access
  operation_count: 12
  slug: cloudidr-agentic-access
  summary_line: 12 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://public-api.cloudidr.com
  baseurl_source: declared
  description: The External API from Cloudidr — 12 operation(s) for external.
  name: Cloudidr External API
  phrasing_intents:
  - id: getExternalApiV1FlexcomputeSearch
    intent: Search FlexCompute capacity
    question: Which EC2 instance types are available in a given zone for a date range?
  - id: postExternalApiV1FlexcomputeReserve
    intent: Reserve FlexCompute capacity
    question: How do I reserve a block of EC2 capacity for a future date?
  - id: getExternalApiV1FlexcomputeCapacities
    intent: List FlexCompute capacity policies
    question: What capacity reservation policies do I have?
  - id: getExternalApiV1FlexcomputeDescribeByCidrId
    intent: Describe a FlexCompute capacity policy
    question: What instances and dates are covered by a capacity policy?
  - id: postExternalApiV1FlexcomputePurchase
    intent: Purchase a capacity policy
    question: How do I buy a capacity reservation I've reserved?
  - id: putExternalApiV1FlexcomputeCapacityConfiguration
    intent: Configure a capacity policy's settings
    question: Can I change the VPC or security group on a capacity policy?
  - id: postExternalApiV1FlexcomputeCancel
    intent: Cancel a capacity policy
    question: Can I cancel a capacity reservation and get a refund?
  - id: postExternalApiV1SignIn
    intent: Sign in to FlexCompute
    question: How do I authenticate to the FlexCompute external API?
  phrasing_ops: 12
  slug: cloudidr-external-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/cloudidr/finops/cloudidr-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudidr-finops.yml
- group: design
  href: https://artifacts.apis.io/cloudidr/vocabulary/cloudidr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudidr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cloudidr/agentic-access/cloudidr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudidr-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cloudidr/plans/cloudidr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudidr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cloudidr/rules/cloudidr-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudidr-rules.yml
- group: auth
  href: https://artifacts.apis.io/cloudidr/authentication/cloudidr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudidr-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudidr/errors/cloudidr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudidr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudidr/conformance/cloudidr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudidr-conformance.yml
- group: other
  href: https://artifacts.apis.io/cloudidr/overlays/cloudidr-openapi-overlay.yml
  title: ''
  type: Overlay
  url: overlays/cloudidr-openapi-overlay.yml
- group: agent
  href: https://artifacts.apis.io/cloudidr/llms/cloudidr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudidr-llms.txt
- group: other
  href: https://artifacts.apis.io/cloudidr/a2a/cloudidr-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cloudidr-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cloudidr/well-known/cloudidr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudidr-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudidr/hosts/cloudidr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudidr-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudidr/vendors/cloudidr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudidr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudidr.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudidr.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cloudidr.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.cloudidr.com/blog
- group: start
  title: ''
  type: SignUp
  url: http://llm-ops.cloudidr.com/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudidr.com/guides/llm-ops/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudidr.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloudidr.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/cloudidr/security/cloudidr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudidr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudidr.com/
- group: commercial
  href: https://artifacts.apis.io/cloudidr/terms/cloudidr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudidr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudidr/privacy/cloudidr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudidr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudidr/eligibility/cloudidr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudidr-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cloudidr.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cloudidr.com/.well-known/skills/index.json
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://docs.cloudidr.com/mcp
  - status: 200
    url: https://cloudidr.com/
  reason: no-developer-program
  state: none
created: '2026-10-16'
description: Cloudidr provides a cloud-based identity and access management platform that enables enterprises to securely manage user authentication, authorization, and lifecycle across multiple applications and services. The solution offers features such as single sign‑on (SSO), multi‑factor authentication (MFA), role‑based access control, and automated provisioning. Designed for scalability and compliance, Cloudidr helps organizations meet security standards while simplifying user management and improving operational efficiency.
finops:
- has_sources: true
  method: derived
  name: Cloudidr Finops
  primary_unit: subscription
  service_category: ''
  slug: cloudidr-finops
  template: false
image: https://framerusercontent.com/assets/F2tSiREZaPKoP6x8PGivmwaUFs4.png
layout: provider
modified: '2026-10-16'
name: Cloudidr
nav: Providers
network: true
overview: 'Cloudidr publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: External API. Tagged areas include Company, Identity and Access Management, Cloud, Security, and Artificial Intelligence.


  The Cloudidr catalog on APIs.io includes 1 Spectral governance ruleset.


  Cloudidr''s developer surface includes authentication, pricing, engineering blog, signup flow, getting-started guide, documentation, API reference, and 22 more developer resources.'
plans:
- name: Cloudidr Plans Pricing
  plan_count: 4
  slug: cloudidr-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Cloudidr API Rules
  rule_count: 51
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 7
  slug: cloudidr-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.29
  coverage:
    artifact_dirs: 29
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 57.8
    developer_ergonomics: 48.1
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudidr/cloudidr-2026-11-03T124519.png
security:
- kind: authentication
  name: Cloudidr Authentication
  slug: cloudidr-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cloudidr Domain Security
  slug: cloudidr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cloudidr
tags:
- Company
- Identity and Access Management
- Cloud
- Security
- Artificial Intelligence
- FinOps
website: https://cloudidr.com/
---
