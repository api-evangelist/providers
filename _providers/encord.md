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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API and Python SDK for programmatically managing annotation projects, datasets, ontologies, labels, and workflows within the Encord Annotate platform. Supports creating and retrieving projects an
  name: Encord Annotate API
  slug: encord-annotate-api
- description: API for the Encord Active module, which provides model evaluation, data curation, and active learning capabilities. Allows importing model predictions, computing quality metrics, running embedding-bas
  name: Encord Active API
  slug: encord-active-api
artifact_total: 9
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/encord-team/encord-client-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/encord-team/encord-client-python/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/encord-team/encord-client-python/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/encord/security/encord-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/encord-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/encord/security/encord-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/encord-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://encord.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.encord.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/encord-team
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/encord-team
- group: other
  title: ''
  type: X
  url: https://x.com/encord_team
- group: company
  title: ''
  type: Blog
  url: https://encord.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://encord.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.encord.com/
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/encord/refs/heads/main/plans/encord-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/encord/refs/heads/main/rate-limits/encord-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/encord/refs/heads/main/finops/encord-finops.yml
- group: company
  title: ''
  type: BlogCatalog
  url: https://raw.githubusercontent.com/api-evangelist/encord/refs/heads/main/blogs/blogs.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/encord/refs/heads/main/json-ld/encord-context.jsonld
- group: other
  href: https://artifacts.apis.io/encord/compliance/encord-compliance.yml
  title: ''
  type: Attestations
  url: compliance/encord-compliance.yml
created: 2026-06-12
description: Encord is a computer vision data labeling and model evaluation platform that provides tools and APIs for managing datasets, annotation tasks, labels, and quality workflows at scale. The platform supports multimodal data including images, video, audio, DICOM, point clouds, and text. Encord exposes a REST API and a Python SDK (encord) for programmatically managing projects, datasets, ontologies, storage, and automated labeling workflows. Authentication is handled via SSH private key or service account credentials, with separate US and UK API endpoints available. Encord is used by AI teams in healthcare, autonomous systems, and other industries to accelerate model development by streamlining data curation, annotation, and evaluation pipelines.
finops:
- has_sources: false
  method: generated
  name: Encord Finops
  primary_unit: ''
  service_category: ''
  slug: encord-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/encord.png
jsonld:
- class_count: 0
  name: Encord Context
  property_count: 0
  slug: encord-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.encord.com over HTTP.
  name: Encord MCP Server
  slug: encord
modified: '2026-06-12'
name: Encord
nav: Providers
network: true
overview: 'Encord is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Computer Vision, Data Labeling, Annotation, Machine Learning, and Model Evaluation.


  The Encord catalog on APIs.io includes 1 JSON-LD context.


  Encord''s developer surface includes documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Encord Plans Pricing
  plan_count: 3
  slug: encord-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: Encord Rate Limits
  slug: encord-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    - against: base
      contribution: 0.22
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 22.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 48.0
    catalog_earned_first_party: 0.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 45.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 22.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/encord/encord-2026-06-20T180648.png
security:
- kind: domain-security
  name: Encord Domain Security
  slug: encord-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Encord Trust Center
  slug: encord-trust-center
  summary_line: SOC 2, HIPAA
slug: encord
tags:
- Computer Vision
- Data Labeling
- Annotation
- Machine Learning
- Model Evaluation
- Dataset Management
- Artificial Intelligence
- Image Annotation
- Video Annotation
- DICOM
- Active Learning
- Quality Assurance
website: https://encord.com/
---
