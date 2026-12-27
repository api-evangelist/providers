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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: VNC Agentic Access
  operation_count: 7
  slug: vnc-agentic-access
  summary_line: 7 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The VNC Connect API Access feature enables programmatic management of devices registered to a team account, supporting device inventory, renaming, deduplication, and integration with ITSM tools. Authe
  name: VNC Connect Management API
  slug: vnc-connect-api
- description: Cross-platform SDK for embedding VNC Viewer and Server functionality into applications. Available for C, Java, Python, .NET, and JavaScript. Supports direct TCP/UDP connections, VNC Cloud brokering, e
  name: VNC Developer SDK
  slug: vnc-sdk
- baseURL: https://api.vnc.com/cloud/1.1
  baseurl_source: declared
  description: Manage cloud addresses for VNC Cloud connectivity brokering.
  name: VNC Cloud Addresses API
  phrasing_intents:
  - id: createCloudAddress
    intent: Create a cloud address
    question: How do I give a device a stable cloud address to join VNC Cloud?
  - id: listCloudAddresses
    intent: List cloud addresses
    question: Which cloud addresses exist in my account?
  - id: getCloudAddress
    intent: Get a cloud address
    question: What groups and access control does a specific cloud address have?
  - id: updateCloudAddress
    intent: Update a cloud address
    question: How do I change the groups or access control on an existing cloud address?
  - id: resetCloudAddressPassword
    intent: Reset a cloud address password
    question: How do I rotate the password on a cloud address?
  - id: deleteCloudAddress
    intent: Delete a cloud address
    question: How do I remove a cloud address from my account?
  - id: checkCloudAddressReady
    intent: Check a cloud address is ready
    question: Have recent changes to my cloud address been propagated?
  phrasing_ops: 7
  slug: vnc-cloud-addresses-api
artifact_total: 23
collections:
- collection_type: postman
  name: VNC Cloud Cloud Addresses API
  slug: postman-vnc-cloud-addresses-api
- collection_type: open
  name: VNC Cloud Cloud Addresses API
  slug: open-vnc-cloud-addresses-api
- collection_type: open
  name: VNC Cloud API
  slug: open-vnc-cloud
common:
- group: commercial
  href: https://artifacts.apis.io/vnc/plans/vnc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vnc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vnc/rate-limits/vnc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vnc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vnc/finops/vnc-finops.yml
  title: ''
  type: FinOps
  url: finops/vnc-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.realvnc.com/en/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.realvnc.com/en/blog/feed/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/vnc/overview
- group: agent
  href: https://artifacts.apis.io/vnc/agentic-access/vnc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vnc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vnc/security/vnc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vnc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vnc/security/vnc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vnc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vnc/security/vnc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vnc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vnc/authentication/vnc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vnc-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/realvnc
- group: company
  title: ''
  type: Website
  url: https://www.realvnc.com/en/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://www.realvnc.com/en/developer/docs/latest/
- group: docs
  href: https://artifacts.apis.io/vnc/openapi/_original/vnc-cloud-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/vnc-cloud-openapi.yml
- group: docs
  href: https://artifacts.apis.io/vnc/json-schema/vnc-cloud-address-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/vnc-cloud-address-schema.json
- group: design
  href: https://artifacts.apis.io/vnc/json-structure/vnc-cloud-address-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/vnc-cloud-address-structure.json
- group: design
  href: https://artifacts.apis.io/vnc/json-ld/vnc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vnc-context.jsonld
- group: design
  href: https://artifacts.apis.io/vnc/vocabulary/vnc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vnc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vnc/rules/vnc-rules.yml
  title: ''
  type: SpectralRules
  url: rules/vnc-rules.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.realvnc.com/en/developer/docs/latest/overview.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/realvnc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/realvnc-labs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.realvnc.com/en/connect/pricing/
- group: operate
  title: ''
  type: Support
  url: https://help.realvnc.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.realvnc.com/en/legal/
- group: commercial
  href: https://artifacts.apis.io/vnc/terms/vnc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vnc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vnc/eligibility/vnc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vnc-eligibility.yml
created: '2025'
description: RealVNC provides the VNC Connect remote desktop platform and VNC Developer SDK, enabling organizations to embed secure remote access into products and automate device management. The VNC Cloud REST API manages cloud address allocation and connectivity brokering, while the VNC Developer SDK (C, Java, Python, .NET, JavaScript) enables embedding Viewer and Server capabilities into applications.
examples:
- key_count: 2
  name: VNC Createcloudaddress Example
  slug: vnc-createCloudAddress-example
- key_count: 2
  name: VNC Deletecloudaddress Example
  slug: vnc-deleteCloudAddress-example
- key_count: 2
  name: VNC Getcloudaddress Example
  slug: vnc-getCloudAddress-example
- key_count: 2
  name: VNC Listcloudaddresses Example
  slug: vnc-listCloudAddresses-example
finops:
- has_sources: true
  method: derived
  name: VNC Finops
  primary_unit: active connection
  service_category: ''
  slug: vnc-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vnc.png
json_schemas:
- name: VNC Cloud Address
  property_count: 4
  slug: vnc-cloud-address
json_structures:
- name: VNC Cloud Address Structure
  property_count: 0
  slug: vnc-cloud-address-structure
jsonld:
- class_count: 13
  name: Vnc Context
  property_count: 1
  slug: vnc-context
layout: provider
modified: '2026-10-06'
name: VNC
nav: Providers
network: true
overview: 'VNC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Cloud Addresses API, and 2 more. Tagged areas include Remote Desktop, Remote Access, VNC, Networking, and Screen Sharing.


  The VNC catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  VNC''s developer surface includes engineering blog, authentication, documentation, getting-started guide, pricing, support, and 22 more developer resources.'
plans:
- name: VNC Plans Pricing
  plan_count: 5
  slug: vnc-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: VNC Rate Limits
  slug: vnc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: VNC — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: vnc-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: VNC API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 5
  slug: vnc-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.44
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.4
    catalog_earned_first_party: 12.0
    catalog_gap: 43.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 27.3
    contract_quality: 73.6
    developer_ergonomics: 47.7
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vnc/vnc-2026-06-20T201123.png
security:
- kind: authentication
  name: VNC Authentication
  slug: vnc-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: VNC Domain Security
  slug: vnc-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: VNC Vulnerability Disclosure
  slug: vnc-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: VNC Trust Center
  slug: vnc-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: vnc
tags:
- Remote Desktop
- Remote Access
- VNC
- Networking
- Screen Sharing
website: https://www.realvnc.com/en/developer/
---
