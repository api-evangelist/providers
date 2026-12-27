---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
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
    mcp_server: verified
    mcp_tool_quality: half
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API and Python SDK for managing annotation projects, datasets, folders, items, annotations, annotation classes, exports, custom metadata, subsets, images, and team operations on the SuperAnnotate
  name: SuperAnnotate API
  slug: superannotate-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/superannotate/security/superannotate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/superannotate-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/superannotate/security/superannotate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superannotate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.superannotate.com
- group: docs
  title: ''
  type: Documentation
  url: https://doc.superannotate.com/docs/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superannotateai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/superannotate/
- group: other
  title: ''
  type: X
  url: https://x.com/superannotate
- group: company
  title: ''
  type: Blog
  url: https://www.superannotate.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.superannotate.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.superannotate.com/
- group: commercial
  href: https://artifacts.apis.io/superannotate/plans/superannotate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superannotate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/superannotate/rate-limits/superannotate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/superannotate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/superannotate/finops/superannotate-finops.yml
  title: ''
  type: FinOps
  url: finops/superannotate-finops.yml
- group: company
  href: https://artifacts.apis.io/superannotate/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/superannotate/json-ld/superannotate-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/superannotate-context.jsonld
- group: other
  href: https://artifacts.apis.io/superannotate/compliance/superannotate-compliance.yml
  title: ''
  type: Attestations
  url: compliance/superannotate-compliance.yml
created: 2026-06-12
description: SuperAnnotate is an AI data annotation platform purpose-built for computer vision and NLP teams that need to build, fine-tune, and iterate machine learning models with high-quality training data. The platform provides a Python SDK and REST API for managing annotation projects, datasets, folders, items, annotation classes, exports, and team workflows programmatically. SuperAnnotate's Orchestrate module enables event-driven automation pipelines with configurable compute hours, while Agent Hub offers MCP server integration for AI agent workflows. The platform integrates natively with AWS, GCP, Azure, Databricks, and Snowflake, supporting enterprise-grade data governance and security requirements.
finops:
- has_sources: false
  method: generated
  name: SuperAnnotate Finops
  primary_unit: ''
  service_category: ''
  slug: superannotate-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/superannotate.png
jsonld:
- class_count: 22
  name: Superannotate Context
  property_count: 26
  slug: superannotate-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.superannotate.com over HTTP; 10 tools listed.
  name: SuperAnnotate MCP Server
  slug: superannotate
modified: '2026-06-12'
name: SuperAnnotate
nav: Providers
network: true
overview: 'SuperAnnotate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Annotation, Data Labeling, Computer Vision, and Natural Language Processing.


  The SuperAnnotate catalog on APIs.io includes 1 JSON-LD context.


  SuperAnnotate''s developer surface includes documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: SuperAnnotate Plans Pricing
  plan_count: 3
  slug: superannotate-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: SuperAnnotate Rate Limits
  slug: superannotate-rate-limits
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 23.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 23.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/superannotate/superannotate-2026-06-20T194708.png
security:
- kind: domain-security
  name: SuperAnnotate Domain Security
  slug: superannotate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SuperAnnotate Trust Center
  slug: superannotate-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: superannotate
tags:
- Artificial Intelligence
- Annotation
- Data Labeling
- Computer Vision
- Natural Language Processing
- Machine Learning
- Training Data
- Image Annotation
- Video Annotation
- Text Annotation
- Audio Annotation
- MLOps
website: https://www.superannotate.com
---
