---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: derived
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Caddy Agentic Access
  operation_count: 11
  slug: caddy-agentic-access
  summary_line: 11 operations · 7 acting · 1 human-in-the-loop
api_count: 6
apis:
- description: Caddy exposes a RESTful administration API on localhost:2019 by default for dynamically loading and modifying server configuration at runtime without restarts. Endpoints support loading full JSON conf
  name: Caddy Admin API
  slug: caddy-admin-api
- baseURL: http://localhost:2019
  baseurl_source: declared
  description: The Adapt API from Caddy — 1 operation(s) for adapt.
  name: Caddy Adapt API
  phrasing_intents:
  - id: adaptConfig
    intent: Convert a Caddyfile to JSON
    question: How do I turn a Caddyfile into JSON without loading it?
  phrasing_ops: 1
  slug: caddy-adapt-api
- baseURL: http://localhost:2019
  baseurl_source: declared
  description: The Configuration API from Caddy — 1 operation(s) for configuration.
  name: Caddy Configuration API
  phrasing_intents:
  - id: getConfigPath
    intent: Read the running configuration at a path
    question: How do I read the current Caddy configuration at a given path?
  - id: postConfigPath
    intent: Append to configuration at a path
    question: How do I append a new site to the config at a path?
  - id: putConfigPath
    intent: Create or overwrite configuration at a path
    question: How do I create a new site block in the running config at a path?
  - id: patchConfigPath
    intent: Replace values in configuration at a path
    question: How do I change an existing value in the running config at a path?
  - id: deleteConfigPath
    intent: Remove configuration at a path
    question: How do I remove a site block from the running config at a path?
  phrasing_ops: 5
  slug: caddy-configuration-api
- baseURL: http://localhost:2019
  baseurl_source: declared
  description: The Lifecycle API from Caddy — 2 operation(s) for lifecycle.
  name: Caddy Lifecycle API
  phrasing_intents:
  - id: loadConfig
    intent: Replace the active configuration
    question: How do I reload my Caddy configuration without restarting?
  - id: stopServer
    intent: Shut down the server gracefully
    question: How do I stop the Caddy server without killing it?
  phrasing_ops: 2
  slug: caddy-lifecycle-api
- baseURL: http://localhost:2019
  baseurl_source: declared
  description: The PKI API from Caddy — 2 operation(s) for pki.
  name: Caddy PKI API
  phrasing_intents:
  - id: getPkiCa
    intent: Get a PKI certificate authority
    question: What details are stored for a PKI certificate authority?
  - id: getPkiCaCertificates
    intent: Get a PKI CA certificate chain
    question: How do I fetch the certificate chain of a PKI CA?
  phrasing_ops: 2
  slug: caddy-pki-api
- baseURL: http://localhost:2019
  baseurl_source: declared
  description: The Reverse Proxy API from Caddy — 1 operation(s) for reverse proxy.
  name: Caddy Reverse Proxy API
  phrasing_intents:
  - id: getReverseProxyUpstreams
    intent: Show upstream status for reverse proxy
    question: Are my reverse proxy upstreams up and healthy?
  phrasing_ops: 1
  slug: caddy-reverse-proxy-api
artifact_total: 18
collections:
- collection_type: open
  name: Caddy Admin Adapt API
  slug: open-caddy-adapt-api
- collection_type: open
  name: Caddy Admin Adapt Configuration API
  slug: open-caddy-configuration-api
- collection_type: open
  name: Caddy Admin Adapt Lifecycle API
  slug: open-caddy-lifecycle-api
- collection_type: open
  name: Caddy Admin Adapt PKI API
  slug: open-caddy-pki-api
- collection_type: open
  name: Caddy Admin Adapt Reverse Proxy API
  slug: open-caddy-reverse-proxy-api
- collection_type: open
  name: Caddy Admin API
  slug: open-caddy
common:
- group: commercial
  href: https://artifacts.apis.io/caddy/plans/caddy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/caddy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/caddy/rate-limits/caddy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/caddy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/caddy/finops/caddy-finops.yml
  title: ''
  type: FinOps
  url: finops/caddy-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/caddyserver/caddy/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/caddyserver/caddy/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/caddyserver/caddy/blob/master/.github/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/caddyserver/caddy/blob/master/.github/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/caddyserver/caddy/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/caddy/agentic-access/caddy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/caddy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/caddy/security/caddy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caddy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caddyserver.com/
- group: docs
  title: ''
  type: Documentation
  url: https://caddyserver.com/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/caddyserver
- group: operate
  title: ''
  type: Community Forum
  url: https://caddy.community/
- group: other
  title: ''
  type: Download
  url: https://caddyserver.com/download
- group: other
  title: ''
  type: Sponsors
  url: https://github.com/sponsors/mholt
created: '2026-03-27'
description: Caddy is a modern, extensible, open-source web server and reverse proxy written in Go that provides automatic HTTPS via Let's Encrypt, a dynamic JSON-based admin API, a human-friendly Caddyfile configuration format, and a modular architecture with a rich ecosystem of plugins for authentication, observability, and custom behavior.
finops:
- has_sources: false
  method: generated
  name: Caddy Finops
  primary_unit: request
  service_category: API
  slug: caddy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/caddy.png
layout: provider
modified: '2026-05-19'
name: Caddy
nav: Providers
network: true
overview: 'Caddy is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Adapt API, Configuration API, Lifecycle API, and 3 more. Tagged areas include Automatic HTTPS, Go, Load Balancer, Reverse Proxy, and TLS.


  The Caddy catalog on APIs.io includes 1 Spectral governance ruleset.


  Caddy''s developer surface includes documentation and 15 more developer resources.'
plans:
- name: Caddy Plans Pricing
  plan_count: 3
  slug: caddy-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Caddy Rate Limits
  slug: caddy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Caddy API Rules
  rule_count: 36
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 1
  slug: caddy-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: base
      contribution: 2.14
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.11
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 42.5
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 50.0
  previous_composite: 29.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/caddy/caddy-2026-06-20T173835.png
security:
- kind: domain-security
  name: Caddy Domain Security
  slug: caddy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: caddy
tags:
- Automatic HTTPS
- Go
- Load Balancer
- Reverse Proxy
- TLS
- Web Server
website: https://caddyserver.com/
---
