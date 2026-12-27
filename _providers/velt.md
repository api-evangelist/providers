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
    markdown_negotiation: true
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
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: Velt Agentic Access
  operation_count: 35
  slug: velt-agentic-access
  summary_line: 35 operations · 24 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.velt.dev/v2
  baseurl_source: declared
  description: Workspace API keys and auth tokens.
  name: Velt Auth API
  slug: velt-auth-api
- baseURL: https://api.velt.dev/v2
  baseurl_source: declared
  description: Comment threads and annotations rendered by the SDK.
  name: Velt Comments API
  slug: velt-comments-api
- baseURL: https://api.velt.dev/v2
  baseurl_source: declared
  description: Documents and folders that collaboration attaches to.
  name: Velt Documents API
  slug: velt-documents-api
- baseURL: https://api.velt.dev/v2
  baseurl_source: declared
  description: Notifications and inbox/email configuration.
  name: Velt Notifications API
  slug: velt-notifications-api
- baseURL: https://api.velt.dev/v2
  baseurl_source: declared
  description: Top-level tenancy boundary.
  name: Velt Organizations API
  slug: velt-organizations-api
- baseURL: https://api.velt.dev/v2
  baseurl_source: declared
  description: End users and user-group membership.
  name: Velt Users API
  slug: velt-users-api
- baseURL: https://api.velt.dev/v2
  baseurl_source: declared
  description: Advanced webhook endpoints and event subscriptions.
  name: Velt Webhooks API
  slug: velt-webhooks-api
artifact_total: 23
collections:
- collection_type: open
  name: Velt Data (REST) Auth API
  slug: open-velt-auth-api
- collection_type: open
  name: Velt Data (REST) Auth Comments API
  slug: open-velt-comments-api
- collection_type: open
  name: Velt Data (REST) Auth Documents API
  slug: open-velt-documents-api
- collection_type: open
  name: Velt Data (REST) Auth Notifications API
  slug: open-velt-notifications-api
- collection_type: open
  name: Velt Data (REST) Auth Organizations API
  slug: open-velt-organizations-api
- collection_type: open
  name: Velt Data (REST) Auth Users API
  slug: open-velt-users-api
- collection_type: open
  name: Velt Data (REST) Auth Webhooks API
  slug: open-velt-webhooks-api
- collection_type: open
  name: Velt Data (REST) API
  slug: open-velt
common:
- group: other
  href: https://artifacts.apis.io/velt/capabilities/velt-capability-edges.yml
  title: Velt Business Capability Map
  type: CapabilityMap
  url: capabilities/velt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/velt/agentic-access/velt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/velt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/velt/security/velt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/velt-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/velt/security/velt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/velt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/velt/authentication/velt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/velt-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/veltdev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/velt-dev
- group: company
  title: ''
  type: Website
  url: https://velt.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://velt.dev/docs
- group: commercial
  href: https://artifacts.apis.io/velt/plans/velt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/velt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/velt/rate-limits/velt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/velt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/velt/finops/velt-finops.yml
  title: ''
  type: FinOps
  url: finops/velt-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://velt.dev/blog
- group: other
  href: https://artifacts.apis.io/velt/compliance/velt-compliance.yml
  title: ''
  type: Attestations
  url: compliance/velt-compliance.yml
created: '2026-07-01'
description: Velt is a real-time collaboration platform delivered primarily as a client SDK (React components and framework wrappers) for adding presence, live cursors, comments, notifications, huddles, recordings, and live selection to applications. Its server-side surface is the Velt Data (REST) API at api.velt.dev plus signed, retried webhooks, letting backends read and write comments, users, organizations, folders, documents, notifications, and user groups programmatically.
finops:
- has_sources: true
  method: generated
  name: Velt Finops
  primary_unit: ''
  service_category: Developer Tools and Collaboration
  slug: velt-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/velt.png
layout: provider
modified: '2026-07-01'
name: Velt
nav: Providers
network: true
overview: 'Velt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auth API, Comments API, Documents API, and 4 more. Tagged areas include Real-Time Collaboration, Comments, Presence, Notification, and SDK.


  The Velt catalog on APIs.io includes 1 Spectral governance ruleset.


  Velt''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Velt Plans Pricing
  plan_count: 3
  slug: velt-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: Velt Rate Limits
  slug: velt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Velt API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: velt-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.03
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
    contract_quality: 51.2
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 32.0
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
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/velt/velt-2026-09-02T165630.png
security:
- kind: authentication
  name: Velt Authentication
  slug: velt-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Velt Domain Security
  slug: velt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Velt Trust Center
  slug: velt-trust-center
  summary_line: SOC 2, HIPAA
slug: velt
tags:
- Real-Time Collaboration
- Comments
- Presence
- Notification
- SDK
- Webhook
website: https://velt.dev/
---
