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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Signaturely Agentic Access
  operation_count: 27
  slug: signaturely-agentic-access
  summary_line: 27 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.signaturely.com/api/v1
  baseurl_source: declared
  description: List, download, share, remind on, and manage documents.
  name: Signaturely Documents API
  slug: signaturely-documents-api
- baseURL: https://api.signaturely.com/api/v1
  baseurl_source: declared
  description: Organize documents and folders.
  name: Signaturely Folders API
  slug: signaturely-folders-api
- baseURL: https://api.signaturely.com/api/v1
  baseurl_source: declared
  description: Create signature requests from templates and bulk-send from CSV data.
  name: Signaturely Signature Requests API
  slug: signaturely-signature-requests-api
- baseURL: https://api.signaturely.com/api/v1
  baseurl_source: declared
  description: Manage team members and roles.
  name: Signaturely Team API
  slug: signaturely-team-api
- baseURL: https://api.signaturely.com/api/v1
  baseurl_source: declared
  description: Work with reusable templates.
  name: Signaturely Templates API
  slug: signaturely-templates-api
- baseURL: https://api.signaturely.com/api/v1
  baseurl_source: declared
  description: Account information for the authenticated API key.
  name: Signaturely User API
  slug: signaturely-user-api
- baseURL: https://api.signaturely.com/api/v1
  baseurl_source: declared
  description: Subscribe to document lifecycle events.
  name: Signaturely Webhooks API
  slug: signaturely-webhooks-api
artifact_total: 21
collections:
- collection_type: open
  name: Signaturely Documents API
  slug: open-signaturely-documents-api
- collection_type: open
  name: Signaturely Documents Folders API
  slug: open-signaturely-folders-api
- collection_type: open
  name: Signaturely Documents Signature Requests API
  slug: open-signaturely-signature-requests-api
- collection_type: open
  name: Signaturely Documents Team API
  slug: open-signaturely-team-api
- collection_type: open
  name: Signaturely Documents Templates API
  slug: open-signaturely-templates-api
- collection_type: open
  name: Signaturely Documents User API
  slug: open-signaturely-user-api
- collection_type: open
  name: Signaturely Documents Webhooks API
  slug: open-signaturely-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/signaturely/capabilities/signaturely-capability-edges.yml
  title: Signaturely Business Capability Map
  type: CapabilityMap
  url: capabilities/signaturely-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/signaturely/agentic-access/signaturely-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signaturely-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/signaturely/security/signaturely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signaturely-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/signaturely/authentication/signaturely-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signaturely-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/signaturely
- group: company
  title: ''
  type: Website
  url: https://signaturely.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.signaturely.com/
- group: other
  title: ''
  type: APIOverview
  url: https://signaturely.com/api
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.signaturely.com/category/53-api
- group: commercial
  href: https://artifacts.apis.io/signaturely/plans/signaturely-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signaturely-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/signaturely/rate-limits/signaturely-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signaturely-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signaturely/finops/signaturely-finops.yml
  title: ''
  type: FinOps
  url: finops/signaturely-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://signaturely.com/feed/
created: '2026-07-03'
description: 'Signaturely is simple electronic signature software for sending, signing, and managing legally binding documents online. Beyond the web app, Signaturely offers a documented public REST API (base https://api.signaturely.com/api/v1) gated behind separately billed API plans (Gold, Platinum, Titanium). The API is authenticated with an API key ("Authorization: Api-Key {API_KEY}") issued from the account API settings, with OAuth, embedded signing, and embedded requesting available on higher tiers. It lets developers send signature requests from templates, bulk-send from CSV data, manage documents (list, download, share, send reminders, revert, activity), manage templates and folders, manage team members, and subscribe to webhooks for document events. There is no separate "contacts" resource; signers are supplied inline on each signature request.'
finops:
- has_sources: true
  method: generated
  name: Signaturely Finops
  primary_unit: ''
  service_category: E-Signature and Document Automation
  slug: signaturely-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/signaturely.png
layout: provider
modified: '2026-07-03'
name: Signaturely
nav: Providers
network: true
overview: 'Signaturely publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Documents API, Folders API, Signature Requests API, and 4 more. Tagged areas include E-Signature, E-Signature API, Contracts, Signature Requests, and Software-as-a-Service.


  The Signaturely catalog on APIs.io includes 1 Spectral governance ruleset.


  Signaturely''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Signaturely Plans Pricing
  plan_count: 4
  slug: signaturely-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Signaturely Rate Limits
  slug: signaturely-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Signaturely API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 2
  slug: signaturely-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.36
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 49.2
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 26.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/signaturely/signaturely-2026-09-02T155435.png
security:
- kind: authentication
  name: Signaturely Authentication
  slug: signaturely-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Signaturely Domain Security
  slug: signaturely-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: signaturely
tags:
- E-Signature
- E-Signature API
- Contracts
- Signature Requests
- Software-as-a-Service
website: https://signaturely.com
---
