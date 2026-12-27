---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: IPWho.org Agentic Access
  operation_count: 3
  slug: ipwho-org-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.ipwho.org
  baseurl_source: declared
  description: IP geolocation API returning location, timezone, currency, ASN/connection and security signals for a single IP, the caller's own IP, or a bulk list of IPs. Authenticate with an API key sent as an Auth
  name: IPWho.org API
  slug: ipwho-org-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/ipwho-org/agentic-access/ipwho-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ipwho-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ipwho-org/json-ld/ipwho-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ipwho-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/ipwho-org/data-model/ipwho-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ipwho-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/ipwho-org/errors/ipwho-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ipwho-org-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/ipwho-org/well-known/ipwho-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ipwho-org-well-known.yml
- group: build
  href: https://artifacts.apis.io/ipwho-org/integrations/ipwho-org-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ipwho-org-integration-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ipwho.org/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ipwho.org/changelog
- group: other
  href: https://artifacts.apis.io/ipwho-org/capabilities/ipwho-org-capability-edges.yml
  title: IPWho.org Business Capability Map
  type: X-CapabilityMap
  url: capabilities/ipwho-org-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/ipwho-org/rate-limits/ipwho-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ipwho-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ipwho-org/plans/ipwho-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ipwho-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ipwho-org/rules/ipwho-org-rules.yml
  title: ''
  type: Spectral
  url: rules/ipwho-org-rules.yml
- group: design
  href: https://artifacts.apis.io/ipwho-org/vocabulary/ipwho-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ipwho-org-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/ipwho-org/authentication/ipwho-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ipwho-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/ipwho-org/conformance/ipwho-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ipwho-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ipwho-org/llms/ipwho-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ipwho-org-llms.txt
- group: other
  href: https://artifacts.apis.io/ipwho-org/hosts/ipwho-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ipwho-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/ipwho-org/vendors/ipwho-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ipwho-org-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.ipwho.org/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/ipwho-org/security/ipwho-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipwho-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ipwho.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.ipwho.org/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ipwho.org/docs/gettingstarted/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ipwho.org/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.ipwho.org/signup
- group: operate
  title: ''
  type: Contact
  url: https://www.ipwho.org/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lavrox.com/legal/privacy-policy
- group: other
  href: https://artifacts.apis.io/ipwho-org/privacy/ipwho-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ipwho-org-privacy-policy.yml
created: '2026-10-22'
description: IPWho.org provides a fast, accurate, developer‑friendly IP geolocation REST API hosted at api.ipwho.org. It offers single‑IP lookup, bulk lookup, and a self‑lookup (/me) endpoint, returning detailed data on location, timezone, currency, flag, connection, security and user‑agent. The service runs on the independent Lavrox network, delivering low latency and high uptime, with a generous free tier and paid plans. Documentation, pricing, and SDKs for TypeScript, PHP and Python are available.
image: https://www.ipwho.org/og-image.png
json_schemas:
- name: BulkFailure
  property_count: 4
  slug: ipwho-org-bulk-failure
- name: BulkResult
  property_count: 9
  slug: ipwho-org-bulk-result
- name: IpGeoResponse
  property_count: 2
  slug: ipwho-org-ip-geo-response
jsonld:
- class_count: 4
  name: Ipwho Org Context
  property_count: 12
  slug: ipwho-org-context
layout: provider
modified: '2026-12-23'
name: IPWho.org
nav: Providers
network: true
overview: 'IPWho.org publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IP Geolocation, and Free Tier.


  The IPWho.org catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IPWho.org''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, pricing, signup flow, and 21 more developer resources.'
plans:
- name: IPWho.org Plans Pricing
  plan_count: 4
  slug: ipwho-org-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: IPWho.org Rate Limits
  slug: ipwho-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: IPWho.org API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: ipwho-org-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    base: 48.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.49
  coverage:
    artifact_dirs: 25
    catalog_earned: 78.8
    catalog_earned_first_party: 24.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.3
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 46.9
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ipwho-org/ipwho-org-2026-11-03T134029.png
security:
- kind: authentication
  name: IPWho.org Authentication
  slug: ipwho-org-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: IPWho.org Domain Security
  slug: ipwho-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ipwho-org
tags:
- Company
- IP Geolocation
- Free Tier
website: https://www.ipwho.org
---
