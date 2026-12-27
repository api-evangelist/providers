---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Citrix ShareFile Agentic Access
  operation_count: 24
  slug: citrix-sharefile-agentic-access
  summary_line: 24 operations · 11 acting
api_count: 1
apis:
- description: REST API for ShareFile providing access to items, folders, files, users, groups, shares, devices, accounts, and workflows. Authentication uses OAuth 2.0 with multiple supported grant types including a
  name: ShareFile REST API v3
  slug: rest-api-v3
- baseURL: https://{subdomain}.sf-api.com/sf/v3
  baseurl_source: declared
  description: The Accounts API from Citrix ShareFile — 1 operation(s) for accounts.
  name: Citrix ShareFile Accounts API
  slug: citrix-sharefile-accounts-api
- baseURL: https://{subdomain}.sf-api.com/sf/v3
  baseurl_source: declared
  description: The Groups API from Citrix ShareFile — 2 operation(s) for groups.
  name: Citrix ShareFile Groups API
  slug: citrix-sharefile-groups-api
- baseURL: https://{subdomain}.sf-api.com/sf/v3
  baseurl_source: declared
  description: The Items API from Citrix ShareFile — 5 operation(s) for items.
  name: Citrix ShareFile Items API
  slug: citrix-sharefile-items-api
- baseURL: https://{subdomain}.sf-api.com/sf/v3
  baseurl_source: declared
  description: The Sessions API from Citrix ShareFile — 1 operation(s) for sessions.
  name: Citrix ShareFile Sessions API
  slug: citrix-sharefile-sessions-api
- baseURL: https://{subdomain}.sf-api.com/sf/v3
  baseurl_source: declared
  description: The Shares API from Citrix ShareFile — 2 operation(s) for shares.
  name: Citrix ShareFile Shares API
  slug: citrix-sharefile-shares-api
- baseURL: https://{subdomain}.sf-api.com/sf/v3
  baseurl_source: declared
  description: The Users API from Citrix ShareFile — 2 operation(s) for users.
  name: Citrix ShareFile Users API
  slug: citrix-sharefile-users-api
artifact_total: 19
collections:
- collection_type: open
  name: Citrix ShareFile REST API v3 Accounts API
  slug: open-citrix-sharefile-accounts-api
- collection_type: open
  name: Citrix ShareFile REST API v3 Accounts Groups API
  slug: open-citrix-sharefile-groups-api
- collection_type: open
  name: Citrix ShareFile REST API v3 Accounts Items API
  slug: open-citrix-sharefile-items-api
- collection_type: open
  name: Citrix ShareFile REST API v3 Accounts Sessions API
  slug: open-citrix-sharefile-sessions-api
- collection_type: open
  name: Citrix ShareFile REST API v3 Accounts Shares API
  slug: open-citrix-sharefile-shares-api
- collection_type: open
  name: Citrix ShareFile REST API v3 Accounts Users API
  slug: open-citrix-sharefile-users-api
- collection_type: open
  name: Citrix ShareFile REST API v3
  slug: open-citrix-sharefile
common:
- group: company
  title: ''
  type: Blog
  url: https://www.sharefile.com/blogs
- group: other
  href: https://artifacts.apis.io/citrix-sharefile/capabilities/citrix-sharefile-capability-edges.yml
  title: Citrix ShareFile Business Capability Map
  type: CapabilityMap
  url: capabilities/citrix-sharefile-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/citrix-sharefile/agentic-access/citrix-sharefile-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/citrix-sharefile-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/citrix-sharefile/security/citrix-sharefile-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/citrix-sharefile-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/citrix-sharefile/security/citrix-sharefile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citrix-sharefile-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/citrix-sharefile/authentication/citrix-sharefile-authentication.yml
  title: ''
  type: Authentication
  url: authentication/citrix-sharefile-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/citrix-sharefile
- group: company
  title: ''
  type: Website
  url: https://www.sharefile.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.sharefile.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sharefile.com/plans
- group: start
  title: ''
  type: Signup
  url: https://www.sharefile.com/plans
- group: operate
  title: ''
  type: Community
  url: https://community.sharefilesupport.com/
- group: other
  title: ''
  type: Parent Company
  url: https://www.progress.com
- group: agent
  title: ''
  type: LlmsText
  url: https://api.sharefile.com/llms.txt
- group: other
  href: https://artifacts.apis.io/citrix-sharefile/compliance/citrix-sharefile-compliance.yml
  title: ''
  type: Attestations
  url: compliance/citrix-sharefile-compliance.yml
created: '2026-05-11'
description: ShareFile (now part of Progress Software) is a secure document workflow and file sharing platform that lets teams share files, collect e-signatures, request data from clients, and automate document-centric workflows. The ShareFile v3 REST API provides programmatic access to items, folders, files, users, groups, shares, capabilities, and workflows in a customer subdomain, secured with OAuth 2.0.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/citrix-sharefile.png
layout: provider
modified: '2026-10-06'
name: Citrix ShareFile
nav: Providers
network: true
overview: 'Citrix ShareFile publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Accounts API, Groups API, Items API, and 4 more. Tagged areas include File Sharing, Document Workflow, Secure File Transfer, E-Signature, and Client Portal.


  The Citrix ShareFile catalog on APIs.io includes 1 Spectral governance ruleset.


  Citrix ShareFile''s developer surface includes engineering blog, authentication, documentation, pricing, signup flow, and 10 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Citrix ShareFile API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: citrix-sharefile-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 32.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.62
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 32.6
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
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/citrix-sharefile/citrix-sharefile-2026-06-20T174414.png
security:
- kind: authentication
  name: Citrix ShareFile Authentication
  slug: citrix-sharefile-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Citrix ShareFile Domain Security
  slug: citrix-sharefile-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Citrix ShareFile Trust Center
  slug: citrix-sharefile-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR, CSA STAR
slug: citrix-sharefile
tags:
- File Sharing
- Document Workflow
- Secure File Transfer
- E-Signature
- Client Portal
- Content Collaboration
website: https://www.sharefile.com
---
