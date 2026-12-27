---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    consent_identity: signal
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: V7 Agentic Access
  operation_count: 25
  slug: v7-labs-agentic-access
  summary_line: 25 operations · 14 acting
api_count: 1
apis:
- baseURL: https://darwin.v7labs.com/api
  baseurl_source: declared
  description: Read and import item annotations.
  name: V7 Annotations API
  slug: v7-labs-annotations-api
- baseURL: https://darwin.v7labs.com/api
  baseurl_source: declared
  description: Manage annotation classes (labeling taxonomy).
  name: V7 Classes API
  slug: v7-labs-classes-api
- baseURL: https://darwin.v7labs.com/api
  baseurl_source: declared
  description: Create and manage datasets.
  name: V7 Datasets API
  slug: v7-labs-datasets-api
- baseURL: https://darwin.v7labs.com/api
  baseurl_source: declared
  description: Request and manage dataset exports (releases).
  name: V7 Exports API
  slug: v7-labs-exports-api
- baseURL: https://darwin.v7labs.com/api
  baseurl_source: declared
  description: Register, upload, list, and manage dataset items.
  name: V7 Items API
  slug: v7-labs-items-api
- baseURL: https://darwin.v7labs.com/api
  baseurl_source: declared
  description: Manage multi-stage annotation workflows and stages.
  name: V7 Workflows API
  slug: v7-labs-workflows-api
artifact_total: 22
collections:
- collection_type: open
  name: V7 Darwin Annotations API
  slug: open-v7-labs-annotations-api
- collection_type: open
  name: V7 Darwin Annotations Classes API
  slug: open-v7-labs-classes-api
- collection_type: open
  name: V7 Darwin Annotations Datasets API
  slug: open-v7-labs-datasets-api
- collection_type: open
  name: V7 Darwin Annotations Exports API
  slug: open-v7-labs-exports-api
- collection_type: open
  name: V7 Darwin Annotations Items API
  slug: open-v7-labs-items-api
- collection_type: open
  name: V7 Darwin Annotations Workflows API
  slug: open-v7-labs-workflows-api
- collection_type: open
  name: V7 Darwin API
  slug: open-v7-labs
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.v7labs.com/pricing
- group: agent
  href: https://artifacts.apis.io/v7-labs/agentic-access/v7-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/v7-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/v7-labs/security/v7-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/v7-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/v7-labs/security/v7-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/v7-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/v7-labs/security/v7-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/v7-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/v7-labs/authentication/v7-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/v7-labs-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/v7labs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/v7labs
- group: company
  title: ''
  type: Website
  url: https://www.v7labs.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.v7labs.com
- group: commercial
  href: https://artifacts.apis.io/v7-labs/plans/v7-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/v7-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/v7-labs/rate-limits/v7-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/v7-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/v7-labs/finops/v7-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/v7-labs-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.v7labs.com/blog
- group: other
  href: https://artifacts.apis.io/v7-labs/compliance/v7-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/v7-labs-compliance.yml
created: '2026-06-21'
description: V7 is an AI training-data and document-automation company. V7 Darwin is a training-data platform for labeling images, video, and documents and orchestrating human-in-the-loop annotation workflows; V7 Go automates document-intensive knowledge work with agentic AI. The Darwin REST API at https://darwin.v7labs.com/api manages datasets, items, annotations, classes, workflow stages, and exports using ApiKey authentication.
finops:
- has_sources: true
  method: generated
  name: V7 Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: v7-labs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/v7-labs.png
layout: provider
modified: '2026-06-21'
name: V7
nav: Providers
network: true
overview: 'V7 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Annotations API, Classes API, Datasets API, and 3 more. Tagged areas include Artificial Intelligence, Training Data, Data Labeling, Annotation, and Document AI.


  The V7 catalog on APIs.io includes 1 Spectral governance ruleset.


  V7''s developer surface includes pricing, authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: V7 Plans Pricing
  plan_count: 1
  slug: v7-labs-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 4
  name: V7 Rate Limits
  slug: v7-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: V7 API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: v7-labs-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.34
      facet: regulatory
      mean: 15.1
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 36.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.79
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 37.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/v7-labs/v7-labs-2026-09-02T165453.png
security:
- kind: authentication
  name: V7 Authentication
  slug: v7-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: V7 Domain Security
  slug: v7-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: V7 Vulnerability Disclosure
  slug: v7-labs-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: V7 Trust Center
  slug: v7-labs-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: v7-labs
tags:
- Artificial Intelligence
- Training Data
- Data Labeling
- Annotation
- Document AI
- Computer Vision
website: https://www.v7labs.com
---
