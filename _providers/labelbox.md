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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL API for programmatic access to Labelbox platform resources including datasets, projects, labels, ontologies, and model evaluation workflows. Labelbox recommends using the Python SDK as a wrapp
  name: Labelbox GraphQL API
  slug: labelbox-graphql-api
- description: REST API providing access to Labelbox platform resources. Available at https://api.labelbox.com/api/v1, this endpoint complements the GraphQL API for operations that benefit from RESTful conventions.
  name: Labelbox REST API
  slug: labelbox-rest-api
artifact_total: 10
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Labelbox/labelbox-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Labelbox/labelbox-python/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Labelbox/labelbox-python/blob/develop/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Labelbox/labelbox-python/blob/develop/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/Labelbox/labelbox-python/blob/develop/LICENSE
- group: auth
  href: https://artifacts.apis.io/labelbox/security/labelbox-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/labelbox-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/labelbox/security/labelbox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/labelbox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/labelbox/security/labelbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/labelbox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://labelbox.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.labelbox.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Labelbox
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/labelbox
- group: other
  title: ''
  type: X
  url: https://x.com/labelbox
- group: company
  title: ''
  type: Blog
  url: https://labelbox.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://labelbox.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.labelbox.com
- group: docs
  title: ''
  type: PythonSDKDocumentation
  url: https://labelbox-python.readthedocs.io/en/latest/
- group: other
  title: ''
  type: PyPI
  url: https://pypi.org/project/labelbox/
- group: commercial
  href: https://artifacts.apis.io/labelbox/plans/labelbox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/labelbox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/labelbox/rate-limits/labelbox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/labelbox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/labelbox/finops/labelbox-finops.yml
  title: ''
  type: FinOps
  url: finops/labelbox-finops.yml
- group: company
  href: https://artifacts.apis.io/labelbox/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/labelbox/json-ld/labelbox-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/labelbox-context.jsonld
- group: other
  href: https://artifacts.apis.io/labelbox/compliance/labelbox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/labelbox-compliance.yml
created: 2026-06-12
description: 'Labelbox is an enterprise-grade data labeling and AI training data platform that enables teams to build, manage, and evaluate machine learning models. The platform provides a REST API and a GraphQL API (endpoint: https://api.labelbox.com/graphql) for programmatic access to datasets, annotation projects, labels, ontologies, and model evaluation workflows. Labelbox strongly recommends using its official Python SDK rather than querying the GraphQL API directly, as GraphQL endpoints may change without notice. The platform also supports JavaScript/TypeScript through a Node.js SDK and offers notebook-based examples via its GitHub organization.'
finops:
- has_sources: false
  method: generated
  name: Labelbox Finops
  primary_unit: ''
  service_category: ''
  slug: labelbox-finops
  template: true
graphqls:
- description: The Labelbox GraphQL API provides programmatic access to the full range of Labelbox platform resources, including projects, datasets, data rows, labels, ontologies, model runs, and annotation imports.
  name: Labelbox GraphQL API
  slug: labelbox-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/labelbox.png
jsonld:
- class_count: 0
  name: Labelbox Context
  property_count: 29
  slug: labelbox-context
layout: provider
modified: '2026-06-12'
name: Labelbox
nav: Providers
network: true
overview: 'Labelbox is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Data Labeling, AI Training, Machine Learning, Annotation, and Computer Vision.


  The Labelbox catalog on APIs.io includes 1 JSON-LD context.


  Labelbox''s developer surface includes documentation, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: Labelbox Plans Pricing
  plan_count: 2
  slug: labelbox-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Labelbox Rate Limits
  slug: labelbox-rate-limits
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: base
      contribution: 5.44
      facet: open_source
      score: 85.0
      weight: 0.1
    base: 30.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.24
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 0.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 50.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 47.6
  open_source:
    applies: true
    score: 85.0
  previous_composite: 37.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/labelbox/labelbox-2026-06-20T184245.png
security:
- kind: domain-security
  name: Labelbox Domain Security
  slug: labelbox-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Labelbox Vulnerability Disclosure
  slug: labelbox-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Labelbox Trust Center
  slug: labelbox-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: labelbox
tags:
- Data Labeling
- AI Training
- Machine Learning
- Annotation
- Computer Vision
- RLHF
- Model Evaluation
- Dataset Management
- GraphQL
- Python SDK
website: https://labelbox.com
---
