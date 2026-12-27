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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Credly Agentic Access
  operation_count: 15
  slug: credly-agentic-access
  summary_line: 15 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.credly.com/v1
  baseurl_source: declared
  description: Reusable credential designs badges are issued against.
  name: Credly Badge Templates API
  phrasing_intents:
  - id: listBadgeTemplates
    intent: List badge templates
    question: Which badge templates exist for my organization?
  - id: createBadgeTemplate
    intent: Create a badge template
    question: How do I create a new badge template?
  - id: getBadgeTemplate
    intent: Get a badge template
    question: What are the details of one badge template?
  - id: updateBadgeTemplate
    intent: Update a badge template
    question: How do I rename or relabel an existing badge template?
  - id: deleteBadgeTemplate
    intent: Delete a badge template
    question: How do I delete a badge template?
  phrasing_ops: 5
  slug: credly-badge-templates-api
- baseURL: https://api.credly.com/v1
  baseurl_source: declared
  description: Organization event feed (mirrors webhook events).
  name: Credly Events API
  phrasing_intents:
  - id: listEvents
    intent: List events for an organization
    question: What events has my organization had, like badges created or deleted?
  phrasing_ops: 1
  slug: credly-events-api
- baseURL: https://api.credly.com/v1
  baseurl_source: declared
  description: Badges issued to recipients from a badge template.
  name: Credly Issued Badges API
  phrasing_intents:
  - id: listIssuedBadges
    intent: List issued badges
    question: Which badges has my organization issued?
  - id: issueBadge
    intent: Issue a badge to a recipient
    question: How do I issue a badge to someone from a template?
  - id: getIssuedBadge
    intent: Retrieve an issued badge
    question: What details are stored on a badge I already issued?
  - id: replaceIssuedBadge
    intent: Replace an issued badge
    question: How do I correct a recipient's name on a badge I already issued?
  - id: revokeIssuedBadge
    intent: Revoke an issued badge
    question: How do I revoke a badge I issued by mistake?
  phrasing_ops: 5
  slug: credly-issued-badges-api
- baseURL: https://api.credly.com/v1
  baseurl_source: declared
  description: Open Badges Infrastructure endpoints for public verification.
  name: Credly OBI Recipients API
  phrasing_intents:
  - id: getObiIssuer
    intent: Get an organization's OBI issuer profile
    question: How do I get the Open Badges issuer profile for my organization?
  - id: getObiBadgeAssertion
    intent: Get a recipient's OBI badge assertion
    question: How do I get a recipient's issued badge as an Open Badges assertion?
  phrasing_ops: 2
  slug: credly-obi-recipients-api
- baseURL: https://api.credly.com/v1
  baseurl_source: declared
  description: Organization details and employees directory.
  name: Credly Organizations API
  phrasing_intents:
  - id: getOrganization
    intent: Get an issuing organization's details
    question: What are the details of my issuing organization?
  - id: listEmployees
    intent: List employees of an organization
    question: Who are the employees in my issuing organization?
  phrasing_ops: 2
  slug: credly-organizations-api
artifact_total: 19
collections:
- collection_type: open
  name: Credly Web Service Badge Templates API
  slug: open-credly-badge-templates-api
- collection_type: open
  name: Credly Web Service Badge Templates Events API
  slug: open-credly-events-api
- collection_type: open
  name: Credly Web Service Badge Templates Issued Badges API
  slug: open-credly-issued-badges-api
- collection_type: open
  name: Credly Web Service Badge Templates OBI Recipients API
  slug: open-credly-obi-recipients-api
- collection_type: open
  name: Credly Web Service Badge Templates Organizations API
  slug: open-credly-organizations-api
- collection_type: open
  name: Credly Web Service API
  slug: open-credly
common:
- group: company
  title: ''
  type: Blog
  url: https://learn.credly.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://learn.credly.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/credly/capabilities/credly-capability-edges.yml
  title: Credly Business Capability Map
  type: CapabilityMap
  url: capabilities/credly-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/credly/agentic-access/credly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/credly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/credly/security/credly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/credly/authentication/credly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/credly-authentication.yml
- group: auth
  href: https://artifacts.apis.io/credly/scopes/credly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/credly-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/credly
- group: company
  title: ''
  type: Website
  url: https://credly.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.credly.com/browse/docs/getting-started
- group: commercial
  href: https://artifacts.apis.io/credly/plans/credly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/credly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/credly/rate-limits/credly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/credly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/credly/finops/credly-finops.yml
  title: ''
  type: FinOps
  url: finops/credly-finops.yml
created: '2026-07-05'
description: Credly is a digital credential and open badge platform, owned by Pearson (acquired 2022), used by more than 2,000 organizations to issue, manage, and verify verifiable digital badges and certifications. The Credly Web Service API (base https://api.credly.com/v1, with a sandbox at https://sandbox-api.credly.com/v1) lets issuing organizations create and manage badge templates, issue and revoke badges to recipients, read organization and employee data, pull an events feed, and expose recipient credentials via Open Badges Infrastructure (OBI) endpoints. Authentication is HTTP Basic (the organization's authorization_token as the username with a blank password) or OAuth 2.0 client_credentials. Real-time notifications are delivered via outbound webhooks (HTTPS POST callbacks), not a WebSocket.
finops:
- has_sources: true
  method: generated
  name: Credly Finops
  primary_unit: ''
  service_category: Identity and Credentialing
  slug: credly-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/credly.png
layout: provider
modified: '2026-10-06'
name: Credly
nav: Providers
network: true
overview: 'Credly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Badge Templates API, Events API, Issued Badges API, and 2 more. Tagged areas include Digital Credentials, Open Badges, Badging, Certification, and Verifiable Credentials.


  The Credly catalog on APIs.io includes 1 Spectral governance ruleset.


  Credly''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Credly Plans Pricing
  plan_count: 2
  slug: credly-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: Credly Rate Limits
  slug: credly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Credly API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 1
  slug: credly-rules
scopes:
- name: Credly Scopes
  scope_count: 3
  slug: credly-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.87
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 29.9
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
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/credly/credly-2026-07-25T210721.png
security:
- kind: authentication
  name: Credly Authentication
  slug: credly-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Credly Domain Security
  slug: credly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: credly
tags:
- Digital Credentials
- Open Badges
- Badging
- Certification
- Verifiable Credentials
- Pearson
website: https://credly.com
---
