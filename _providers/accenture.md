---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/accenture/plans/accenture-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accenture-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/accenture/rate-limits/accenture-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/accenture-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/accenture/finops/accenture-finops.yml
  title: ''
  type: FinOps
  url: finops/accenture-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.accenture.com/en/insights
- group: auth
  href: https://artifacts.apis.io/accenture/security/accenture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accenture-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/accenture
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/accenture
- group: company
  title: ''
  type: Website
  url: https://www.accenture.com/
- group: company
  title: ''
  type: Careers
  url: https://www.accenture.com/us-en/careers
- group: other
  title: ''
  type: AIPlatform
  url: https://www.accenture.com/us-en/services/data-ai/ai-refinery-platform
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/accenture/mercury-go
created: '2026-05-05'
description: A global professional services company providing consulting, technology, and outsourcing services. Serves clients across more than 40 industries in over 120 countries with expertise in digital transformation, cloud, and AI.
features:
- description: Accenture's reference platform for building and deploying generative-AI agents and pipelines for clients; delivered as engagements, not as a public API product.
  name: AI Refinery Platform
- description: Industry-specific AI accelerators packaged for client deployments across manufacturing, energy, life sciences, and financial services.
  name: Industrial AI
- description: Migration, modernization, and managed services for hyperscale cloud and data platforms (AWS, Azure, GCP, Snowflake, Databricks).
  name: Cloud & Data Services
- description: Internal SAP-focused delivery platform Accenture uses on client SAP S/4HANA transformations; not a public API.
  name: myConcerto
- description: Accenture's intelligent-operations platform used inside managed-services engagements.
  name: SynOps
finops:
- has_sources: true
  method: generated
  name: Accenture Finops
  primary_unit: ''
  service_category: Professional Services
  slug: accenture-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/accenture.png
integrations:
- description: Strategic partnership delivering AWS migration, modernization, and AI services for joint clients.
  name: AWS
- description: Strategic partnership including the Avanade joint venture for Microsoft-centric delivery.
  name: Microsoft Azure
- description: Strategic partnership for Google Cloud and data / AI implementations.
  name: Google Cloud
- description: One of the largest global SAP implementation partners with deep S/4HANA capability.
  name: SAP
- description: Top Salesforce implementation partner across industries.
  name: Salesforce
- description: Joint go-to-market on enterprise generative-AI built on NVIDIA AI Enterprise.
  name: NVIDIA
layout: provider
modified: '2026-10-06'
name: Accenture
nav: Providers
network: true
overview: 'Accenture is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consulting, Technology, Professional Services, and A2A.


  Accenture''s developer surface includes engineering blog, authentication, and 9 more developer resources.'
plans:
- name: Accenture Plans Pricing
  plan_count: 1
  slug: accenture-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Accenture Rate Limits
  slug: accenture-rate-limits
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    base: 11.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 26.0
    catalog_earned_first_party: 0.0
    catalog_gap: 89.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 39.3
    operational_transparency: 9.5
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/accenture/accenture-2026-06-20T163607.png
security:
- kind: domain-security
  name: Accenture Domain Security
  slug: accenture-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: accenture
tags:
- Consulting
- Technology
- Professional Services
- A2A
use_cases:
- description: Long-form consulting and systems-integration engagements modernizing client landscapes end-to-end.
  name: Digital Transformation Programs
- description: Standing up enterprise generative-AI capabilities, including foundation-model selection, RAG patterns, governance, and operations.
  name: Generative AI Adoption
- description: Run-the-business operations of applications, infrastructure, and security on behalf of clients.
  name: Managed Services
- description: Industry-specific solutions in financial services, life sciences, public sector, energy, and consumer goods.
  name: Industry Solutions
website: https://www.accenture.com/
---
