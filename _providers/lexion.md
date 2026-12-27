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
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Centralized intelligent repository for agreements, surfacing contracts, parties, key dates, and metadata. Lexion offers an enterprise integration API to push contract terms and metadata into external '
  name: Lexion Contract Repository
  slug: contract-repository
- description: AI-based extraction of clauses, key terms, renewal dates, and contract insights, plus AI Contract Assist for review against playbooks. Surfaced through the Lexion product and its enterprise integratio
  name: Lexion Extraction & Insights
  slug: extraction-insights
- description: No-code intake, approval, document-generation, and routing workflows, with email-, Slack-, and Microsoft Teams-driven request submission. Workflow automation is configured in-product; no openly docume
  name: Lexion Workflows
  slug: workflows
- description: Pre-built connectors for Email, Microsoft Word, Salesforce, HubSpot, Slack, Microsoft Teams, Coupa, NetSuite, and DocuSign, plus a custom integration API for connecting Lexion to other business system
  name: Lexion Integrations
  slug: integrations
artifact_total: 10
collections:
- collection_type: open
  name: Lexion API
  slug: open-lexion
common:
- group: auth
  href: https://artifacts.apis.io/lexion/security/lexion-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lexion-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lexion/security/lexion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexion-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lexion
- group: company
  title: ''
  type: Website
  url: https://www.lexion.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.lexion.ai/integrations/api
- group: company
  title: ''
  type: Blog
  url: https://www.lexion.ai/blog
- group: commercial
  href: https://artifacts.apis.io/lexion/plans/lexion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lexion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lexion/rate-limits/lexion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lexion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lexion/finops/lexion-finops.yml
  title: ''
  type: FinOps
  url: finops/lexion-finops.yml
- group: other
  href: https://artifacts.apis.io/lexion/compliance/lexion-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lexion-compliance.yml
created: '2026-06-21'
description: Lexion is an AI-powered contract lifecycle management (CLM) platform that centralizes agreements in an intelligent repository, extracts key terms and dates, and drives no-code intake and approval workflows across legal, sales, procurement, finance, and HR. Founded in 2019 out of the Allen Institute for AI, Lexion was acquired by Docusign in May 2024 for ~$165M and folded into Docusign's Intelligent Agreement Management (IAM) platform and Docusign Navigator. Lexion exposes an enterprise, sales-led integration API but does not publish a self-serve, openly documented public API.
finops:
- has_sources: true
  method: generated
  name: Lexion Finops
  primary_unit: ''
  service_category: Software as a Service
  slug: lexion-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lexion.png
layout: provider
modified: '2026-06-21'
name: Lexion
nav: Providers
network: true
overview: 'Lexion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Contract Repository, Extraction & Insights, Workflows, and 1 more. Tagged areas include Contract Management, Contract Lifecycle Management, Artificial Intelligence, Legal Tech, and Document Extraction.


  Lexion''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Lexion Plans Pricing
  plan_count: 1
  slug: lexion-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: Lexion Rate Limits
  slug: lexion-rate-limits
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 19.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.63
  coverage:
    artifact_dirs: 12
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 33.2
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lexion/lexion-2026-07-25T224955.png
security:
- kind: domain-security
  name: Lexion Domain Security
  slug: lexion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lexion Trust Center
  slug: lexion-trust-center
  summary_line: SOC 2, ISO 27001
slug: lexion
tags:
- Contract Management
- Contract Lifecycle Management
- Artificial Intelligence
- Legal Tech
- Document Extraction
- Workflows
website: https://www.lexion.ai
---
