---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: vLex Agentic Access
  operation_count: 7
  slug: vlex-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 2
apis:
- description: Single sign-on authentication API for corporate vLex accounts. Generates redirect URLs using HMAC authentication for seamless user access to vLex.com from institutional portals.
  name: vLex Remote Authentication API
  slug: remote-auth-api
- baseURL: https://api.vlex.com
  baseurl_source: spec
  description: Identify and anonymize personally identifiable information in text
  name: vLex Anonymization API
  slug: vlex-anonymization-api
- baseURL: https://api.vlex.com
  baseurl_source: spec
  description: Detect and resolve legal citations (vCite)
  name: vLex Citations API
  slug: vlex-citations-api
- baseURL: https://api.vlex.com
  baseurl_source: spec
  description: Classify legal documents and extract key phrases
  name: vLex Classification API
  slug: vlex-classification-api
- baseURL: https://api.vlex.com
  baseurl_source: spec
  description: Retrieve individual legal documents
  name: vLex Documents API
  slug: vlex-documents-api
- baseURL: https://api.vlex.com
  baseurl_source: spec
  description: Search the vLex legal document corpus
  name: vLex Search API
  slug: vlex-search-api
artifact_total: 26
collections:
- collection_type: open
  name: vLex Iceberg Anonymization API
  slug: open-vlex-anonymization-api
- collection_type: open
  name: vLex Iceberg Anonymization Citations API
  slug: open-vlex-citations-api
- collection_type: open
  name: vLex Iceberg Anonymization Classification API
  slug: open-vlex-classification-api
- collection_type: open
  name: vLex Iceberg Anonymization Documents API
  slug: open-vlex-documents-api
- collection_type: open
  name: vLex Iceberg Anonymization API
  slug: open-vlex-iceberg-anonymization
- collection_type: open
  name: vLex Iceberg Legal Research API
  slug: open-vlex-iceberg-legal-research
- collection_type: open
  name: vLex Iceberg Anonymization Search API
  slug: open-vlex-search-api
common:
- group: commercial
  href: https://artifacts.apis.io/vlex/plans/vlex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vlex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vlex/rate-limits/vlex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vlex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vlex/finops/vlex-finops.yml
  title: ''
  type: FinOps
  url: finops/vlex-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/vlex/remote_auth/issues
- group: agent
  href: https://artifacts.apis.io/vlex/agentic-access/vlex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vlex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vlex/security/vlex-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vlex-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vlex/security/vlex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vlex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vlex/authentication/vlex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vlex-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vlex
- group: company
  title: ''
  type: Website
  url: https://vlex.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.vlex.com/
- group: docs
  title: ''
  type: Reference
  url: https://developer.vlex.com/apis
- group: docs
  title: ''
  type: Documentation
  url: https://vlex.com/iceberg-ai
- group: other
  title: ''
  type: UseCases
  url: https://developer.vlex.com/use-cases
- group: build
  title: ''
  type: Integrations
  url: https://vlex.com/integrations
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vlex
- group: other
  title: ''
  type: Product
  url: https://vlex.com/products/fastcase
- group: operate
  title: ''
  type: Support
  url: https://support.vlex.com/
- group: company
  title: ''
  type: Blog
  url: https://vlex.com/news
created: '2025-03-01'
description: vLex (part of Clio) is a global legal intelligence platform that applies AI to ingest, enrich, classify, and deliver insights from over 100 million legal documents across 2,000+ multilingual sources. The vLex Iceberg platform provides REST APIs for legal document anonymization, classification, key phrase extraction, citation detection, and AI-powered legal research. vLex also offers the Fastcase Legal Data API for raw legal data feeds.
examples:
- key_count: 5
  name: vLex Iceberg Anonymization Anonymize Text Example
  slug: vlex-iceberg-anonymization-anonymize-text-example
finops:
- has_sources: true
  method: generated
  name: vLex Finops
  primary_unit: ''
  service_category: Legal Research / Legal AI
  slug: vlex-finops
  template: false
image: https://vlex.com/hubfs/vlex-logo.svg
json_schemas:
- name: vLex Legal Document
  property_count: 10
  slug: vlex-legal-document
json_structures:
- name: vLex Legal Document Structure
  property_count: 0
  slug: vlex-legal-document-structure
jsonld:
- class_count: 11
  name: Vlex Context
  property_count: 23
  slug: vlex-context
layout: provider
modified: '2026-05-19'
name: vLex
nav: Providers
network: true
overview: 'vLex publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Anonymization API, Citations API, Classification API, and 3 more. Tagged areas include Artificial Intelligence, Classification, Legal Research, Legal Tech, and Natural Language Processing.


  The vLex catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  vLex''s developer surface includes authentication, documentation, support, engineering blog, and 15 more developer resources.'
plans:
- name: vLex Plans Pricing
  plan_count: 1
  slug: vlex-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: vLex Rate Limits
  slug: vlex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: vLex — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vlex-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: vLex API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 5
  slug: vlex-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.23
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 69.1
    developer_ergonomics: 44.2
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vlex/vlex-2026-06-20T201112.png
security:
- kind: authentication
  name: vLex Authentication
  slug: vlex-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: vLex Domain Security
  slug: vlex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: vLex Trust Center
  slug: vlex-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: vlex
tags:
- Artificial Intelligence
- Classification
- Legal Research
- Legal Tech
- Natural Language Processing
- Privacy
website: https://vlex.com/
---
