---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.tensor9.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensor9.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tensor9.com/customer/getting-started/overview.md
- group: build
  href: https://artifacts.apis.io/tensor9/cli/tensor9-cli.yml
  title: ''
  type: CLI
  url: cli/tensor9-cli.yml
- group: auth
  href: https://artifacts.apis.io/tensor9/authentication/tensor9-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tensor9-authentication.yml
- group: build
  href: https://artifacts.apis.io/tensor9/packages/tensor9-packages.yml
  title: ''
  type: Packages
  url: packages/tensor9-packages.yml
- group: agent
  href: https://artifacts.apis.io/tensor9/llms/tensor9-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tensor9-llms.txt
- group: design
  href: https://artifacts.apis.io/tensor9/conformance/tensor9-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tensor9-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.tensor9.com/product/security-principles/
- group: auth
  href: https://artifacts.apis.io/tensor9/security/tensor9-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tensor9-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tensor9.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.tensor9.com/book-a-demo/
- group: operate
  title: ''
  type: Support
  url: https://www.tensor9.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.tensor9.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tensor9.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tensor9.com/privacy-policy/
- group: other
  title: ''
  type: X
  url: https://twitter.com/tensor9ine
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/tensor9
- group: commercial
  href: https://artifacts.apis.io/tensor9/terms/tensor9-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tensor9-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tensor9/privacy/tensor9-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tensor9-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tensor9/compliance/tensor9-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tensor9-compliance.yml
- group: other
  href: https://artifacts.apis.io/tensor9/eligibility/tensor9-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tensor9-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tensor9/data-license/tensor9-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tensor9-data-license.yml
created: '2026-07-17'
description: Tensor9 is an enterprise BYOC (bring-your-own-cloud) / any-prem software deployment platform that lets software and AI vendors deploy their existing cloud-native stack into customer-owned environments — other public clouds, private VPCs, Kubernetes, or on-prem data centers — without rearchitecting. It compiles a vendor's existing infrastructure-as-code (Terraform/OpenTofu, CloudFormation, Helm, Docker Compose) into equivalent deployments, running a customer-side appliance and a digital twin so vendors get continuous updates, streamed observability, and zero-trust remote operations while customer data never leaves the customer's boundary. The programmatic surface is the tensor9 CLI / control plane (API-key authenticated); Tensor9 does not publish a public REST/OpenAPI API. Backed by Wing Venture Capital. SOC 2 Type II attested.
image: https://www.tensor9.com/wp-content/uploads/2026/01/OGImage.jpg
layout: provider
modified: '2026-07-21'
name: Tensor9
nav: Providers
network: true
overview: 'Tensor9 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deployment, BYOC, Cloud Portability, and Infrastructure as Code.


  Tensor9''s developer surface includes documentation, getting-started guide, CLI, authentication, pricing, signup flow, support, and 16 more developer resources.'
random_paper: 4
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 27.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.48
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 28.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tensor9/tensor9-2026-09-02T163308.png
security:
- kind: authentication
  name: Tensor9 Authentication
  slug: tensor9-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Tensor9 Domain Security
  slug: tensor9-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: tensor9
tags:
- Company
- Deployment
- BYOC
- Cloud Portability
- Infrastructure as Code
- Kubernetes
- On-Premises
- Security
- DevOps
- CLI
website: https://www.tensor9.com/
---
