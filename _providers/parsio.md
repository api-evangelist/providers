---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Parsio Agentic Access
  operation_count: 27
  slug: parsio-agentic-access
  summary_line: 27 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.parsio.io
  baseurl_source: declared
  description: Upload, parse, list, and retrieve documents and their parsed data.
  name: Parsio Documents API
  slug: parsio-documents-api
- baseURL: https://api.parsio.io
  baseurl_source: declared
  description: Create and manage mailboxes (parsers) and their table fields.
  name: Parsio Mailboxes API
  slug: parsio-mailboxes-api
- baseURL: https://api.parsio.io
  baseurl_source: declared
  description: Manage parsing templates attached to a mailbox.
  name: Parsio Templates API
  slug: parsio-templates-api
- baseURL: https://api.parsio.io
  baseurl_source: declared
  description: Manage webhooks for real-time parsed-data delivery.
  name: Parsio Webhooks API
  slug: parsio-webhooks-api
artifact_total: 17
collections:
- collection_type: open
  name: Parsio Public Documents API
  slug: open-parsio-documents-api
- collection_type: open
  name: Parsio Public Documents Mailboxes API
  slug: open-parsio-mailboxes-api
- collection_type: open
  name: Parsio Public Documents Templates API
  slug: open-parsio-templates-api
- collection_type: open
  name: Parsio Public Documents Webhooks API
  slug: open-parsio-webhooks-api
- collection_type: open
  name: Parsio Public API
  slug: open-parsio
common:
- group: agent
  href: https://artifacts.apis.io/parsio/agentic-access/parsio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parsio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/parsio/security/parsio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/parsio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/parsio/security/parsio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parsio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/parsio/authentication/parsio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parsio-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://parsio.io/blog/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parsio
- group: company
  title: ''
  type: Website
  url: https://parsio.io
- group: docs
  title: ''
  type: Documentation
  url: https://help.parsio.io/public-api
- group: commercial
  href: https://artifacts.apis.io/parsio/plans/parsio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parsio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parsio/rate-limits/parsio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parsio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parsio/finops/parsio-finops.yml
  title: ''
  type: FinOps
  url: finops/parsio-finops.yml
- group: other
  href: https://artifacts.apis.io/parsio/compliance/parsio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/parsio-compliance.yml
created: '2026-06-21'
description: Parsio is an AI-powered document and email parser that extracts structured data from PDFs, emails, and other documents. The Parsio REST API lets developers create mailboxes (parsers), upload documents and emails for parsing, retrieve the extracted structured JSON, and subscribe to webhooks for parsed-data delivery, with four extraction engines (template, AI, GPT, and AI OCR).
finops:
- has_sources: true
  method: generated
  name: Parsio Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: parsio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parsio.png
layout: provider
modified: '2026-06-21'
name: Parsio
nav: Providers
network: true
overview: 'Parsio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Documents API, Mailboxes API, Templates API, and 1 more. Tagged areas include Artificial Intelligence, Document Parsing, Email Parsing, OCR, and Data Extraction.


  The Parsio catalog on APIs.io includes 1 Spectral governance ruleset.


  Parsio''s developer surface includes authentication, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Parsio Plans Pricing
  plan_count: 4
  slug: parsio-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Parsio Rate Limits
  slug: parsio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Parsio API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 5
  slug: parsio-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.92
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 58.4
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 32.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/parsio/parsio-2026-08-07T191457.png
security:
- kind: authentication
  name: Parsio Authentication
  slug: parsio-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Parsio Domain Security
  slug: parsio-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Parsio Trust Center
  slug: parsio-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: parsio
tags:
- Artificial Intelligence
- Document Parsing
- Email Parsing
- OCR
- Data Extraction
website: https://parsio.io
---
