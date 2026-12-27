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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Illumio Policy Compute Engine (PCE) REST API for managing Zero Trust Segmentation — workloads, labels, label groups, security policy, rulesets, IP lists, services, virtual services, enforcement bo
  name: Illumio Core PCE REST API
  slug: illumio-core-pce-rest-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://illumio.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.illumio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.illumio.com/core/
- group: docs
  title: ''
  type: APIReference
  url: https://product-docs-repo.illumio.com/Tech-Docs/Core/24.4/REST-APIs/out/en/index-en.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/illumio
- group: company
  title: ''
  type: Blog
  url: https://www.illumio.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.illumio.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.illumio.com
- group: operate
  href: https://artifacts.apis.io/illumio/lifecycle/illumio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/illumio-lifecycle.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.illumio.com/products/pricing
- group: start
  title: ''
  type: SignUp
  url: https://login.illum.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.illumio.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.illumio.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/illumio/security/illumio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/illumio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/illumio/security/illumio-trust-center.yml
  title: ''
  type: Compliance
  url: security/illumio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/illumio/security/illumio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/illumio-domain-security.yml
- group: build
  href: https://artifacts.apis.io/illumio/packages/illumio-packages.yml
  title: ''
  type: Packages
  url: packages/illumio-packages.yml
- group: build
  href: https://artifacts.apis.io/illumio/packages/illumio-packages.yml
  title: ''
  type: SDKs
  url: packages/illumio-packages.yml
- group: auth
  href: https://artifacts.apis.io/illumio/authentication/illumio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/illumio-authentication.yml
- group: design
  href: https://artifacts.apis.io/illumio/conventions/illumio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/illumio-conventions.yml
- group: design
  href: https://artifacts.apis.io/illumio/lifecycle/illumio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/illumio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/illumio/conformance/illumio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/illumio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/illumio/llms/illumio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/illumio-llms.txt
- group: other
  href: https://artifacts.apis.io/illumio/privacy/illumio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/illumio-privacy-policy.yml
created: '2026-07-17'
description: Illumio is a Zero Trust Segmentation (microsegmentation) cybersecurity company whose platform stops the lateral spread of ransomware and breaches across data centers, cloud, and endpoints. Its Policy Compute Engine (PCE) exposes a REST API (base path /api/v2) for programmatically managing workloads, labels, security policy, rulesets, IP lists, virtual services, enforcement boundaries, and for querying traffic/flow (Illumination) data. Products include Illumio Core for host-based data center and cloud workload segmentation, Illumio CloudSecure for agentless public-cloud segmentation, and Illumio Endpoint. The API is authenticated with an organization-scoped API key (key ID + secret over HTTP Basic) and is accompanied by an official Python REST client, Terraform providers for Illumio Core and CloudSecure, and a certified Ansible collection.
image: https://www.illumio.com/hubfs/Illumio_Logo.svg
layout: provider
modified: '2026-07-19'
name: Illumio
nav: Providers
network: true
overview: 'Illumio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Zero Trust, and Microsegmentation.


  Illumio''s developer surface includes documentation, API reference, engineering blog, support, pricing, signup flow, authentication, and 17 more developer resources.'
random_paper: 3
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 28.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.53
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 29.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/illumio/illumio-2026-07-25T222113.png
security:
- kind: authentication
  name: Illumio Authentication
  slug: illumio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Illumio Domain Security
  slug: illumio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Illumio Trust Center
  slug: illumio-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, FedRAMP, FIPS 140
slug: illumio
tags:
- Company
- Security
- Cybersecurity
- Zero Trust
- Microsegmentation
- Cloud Security
- Networking
- Workload Protection
- Ransomware
- Endpoint Security
website: https://illumio.com
---
