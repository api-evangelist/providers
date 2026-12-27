---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: dynv6 Agentic Access
  operation_count: 11
  slug: dynv6-net-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- description: Single-endpoint HTTP GET API that updates the IPv4 address, IPv6 address and IPv6 prefix of a dynv6 zone using a zone name and HTTP token, with auto and 6to4 values and protocol-specific ipv4.dynv6.co
  name: dynv6 Update API
  slug: dynv6-update-api
- baseURL: https://dynv6.com/api/v2
  baseurl_source: declared
  description: The records API from dynv6, for records.
  name: dynv6 Records API
  slug: dynv6-net-records-api
- baseURL: https://dynv6.com/api/v2
  baseurl_source: declared
  description: The zones API from dynv6, for zones.
  name: dynv6 Zones API
  slug: dynv6-net-zones-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/dynv6-net/agentic-access/dynv6-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dynv6-net-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dynv6-net/rate-limits/dynv6-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dynv6-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dynv6-net/plans/dynv6-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dynv6-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dynv6-net/rules/dynv6-net-rules.yml
  title: ''
  type: Spectral
  url: rules/dynv6-net-rules.yml
- group: design
  href: https://artifacts.apis.io/dynv6-net/json-ld/dynv6-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dynv6-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/dynv6-net/vocabulary/dynv6-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dynv6-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dynv6-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dynv6-net/data-model/dynv6-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dynv6-net-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dynv6-net/changelog/dynv6-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dynv6-net-changelog.yml
- group: design
  href: https://artifacts.apis.io/dynv6-net/conventions/dynv6-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dynv6-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/dynv6-net/lifecycle/dynv6-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dynv6-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dynv6-net/errors/dynv6-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dynv6-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dynv6-net/conformance/dynv6-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dynv6-net-conformance.yml
- group: other
  href: https://artifacts.apis.io/dynv6-net/hosts/dynv6-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dynv6-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/dynv6-net/integrations/dynv6-net-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dynv6-net-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/dynv6-net/authentication/dynv6-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dynv6-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dynv6-net/security/dynv6-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dynv6-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dynv6.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dynv6.com/docs/apis
- group: docs
  title: ''
  type: APIReference
  url: https://dynv6.github.io/api-spec/
- group: operate
  title: ''
  type: ChangeLog
  url: https://dynv6.com/docs/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dynv6
- group: start
  title: ''
  type: SignUp
  url: https://dynv6.com/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://dynv6.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dynv6.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dynv6.com/data-privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dynv6.com/data-privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://dynv6.com/data-privacy
created: '2026-12-23'
description: dynv6 is a free dynamic DNS service for IPv6 and IPv4 operated by Digineo GmbH (Germany). It lets users register hostnames under shared domains such as dynv6.net or delegate their own domains, and keep A/AAAA records and IPv6 prefixes current from routers and scripts. Developers can manage zones and records through a bearer-token REST API, push address changes through a simple HTTP GET Update API or the dyn.com-compatible Remote Access (NIC Update) API, script changes over an SSH shell, or use RFC 2136 Dynamic DNS Updates with TSIG keys. (The harvest stub was titled 'Taskmarket Onchain API' from an a2a-registry agent hosted under a dynv6.net hostname; that agent is not this company.)
image: https://dynv6.github.io/api-spec/dynv6.png
json_schemas:
- name: NewRecord
  property_count: 8
  slug: dynv6-net-new-record
- name: NewZone
  property_count: 3
  slug: dynv6-net-new-zone
- name: RecordRead
  property_count: 11
  slug: dynv6-net-record-read
- name: zone_Zone
  property_count: 6
  slug: dynv6-net-zone-zone
jsonld:
- class_count: 8
  name: Dynv6 Net Context
  property_count: 14
  slug: dynv6-net-context
layout: provider
modified: '2026-12-23'
name: dynv6
nav: Providers
network: true
overview: 'dynv6 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Records API, Zones API, and 1 more. Tagged areas include Company, DNS, Dynamic DNS, IPv6, and Networking.


  The dynv6 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  dynv6''s developer surface includes changelog, authentication, documentation, API reference, signup flow, and 23 more developer resources.'
plans:
- name: dynv6 Plans Pricing
  plan_count: 1
  slug: dynv6-net-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: dynv6 Rate Limits
  slug: dynv6-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: dynv6 API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: dynv6-net-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.56
  coverage:
    artifact_dirs: 25
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 78.8
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: dynv6 Authentication
  slug: dynv6-net-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: dynv6 Domain Security
  slug: dynv6-net-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: dynv6-net-create-zone
  slug: dynv6-net-create-zone
  url: https://artifacts.apis.io/dynv6-net/skills/dynv6-net-create-zone.md
- name: dynv6-manage-zones
  slug: dynv6-net-manage-zones
  url: https://artifacts.apis.io/dynv6-net/skills/dynv6-net-manage-zones.md
- name: dynv6-update-host-records
  slug: dynv6-net-update-host-records
  url: https://artifacts.apis.io/dynv6-net/skills/dynv6-net-update-host-records.md
slug: dynv6-net
tags:
- Company
- DNS
- Dynamic DNS
- IPv6
- Networking
- Domains
- Infrastructure
website: https://dynv6.com/
---
