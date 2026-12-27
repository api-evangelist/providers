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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/trellisconnect-com/authentication/trellisconnect-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trellisconnect-com-authentication.yml
- group: other
  href: https://artifacts.apis.io/trellisconnect-com/hosts/trellisconnect-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trellisconnect-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trellisconnect-com/vendors/trellisconnect-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trellisconnect-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://savvy.insure/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://savvy.insure/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trellisconnect.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trellisconnect
- group: auth
  href: https://artifacts.apis.io/trellisconnect-com/security/trellisconnect-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trellisconnect-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://savvy.insure
- group: other
  href: https://artifacts.apis.io/trellisconnect-com/privacy/trellisconnect-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trellisconnect-com-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: Docs page returns HTML instead of a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.trellisconnect.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Trellis, operating under the Savvy brand, offers an AI‑driven insurance marketplace that helps consumers compare and purchase car insurance. By anonymously gathering rate estimates and presenting personalized quotes, Savvy aims to simplify the insurance buying process while protecting user data. The platform partners with over 80 insurers across the United States, providing a streamlined, commission‑free experience for shoppers seeking better rates.
image: https://savvy.insure/img/og-card.png
json_schemas:
- name: GetAccountAccountidPoliciesResponse
  property_count: 3
  slug: trellisconnect-com-get-account-accountid-policies-response
- name: GetAccountAccountidResponse
  property_count: 5
  slug: trellisconnect-com-get-account-accountid-response
- name: GetTrellisConnect110AccountAccountidPoliciesResponse
  property_count: 3
  slug: trellisconnect-com-get-trellis-connect110-account-accountid-policies-response
- name: GetTrellisConnect110AccountAccountidResponse
  property_count: 3
  slug: trellisconnect-com-get-trellis-connect110-account-accountid-response
jsonld:
- class_count: 4
  name: Trellisconnect Com Context
  property_count: 11
  slug: trellisconnect-com-context
layout: provider
modified: '2026-10-29'
name: Trellis
nav: Providers
network: true
overview: 'Trellis publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Car Insurance, Licensed Agency, and AI Assistant.


  The Trellis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trellis'' developer surface includes authentication, documentation, and 8 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Trellis API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: trellisconnect-com-rules
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 16.6
      score: 18.8
      weight: 0.15
    base: 16.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.32
  coverage:
    artifact_dirs: 21
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 14.7
    developer_ergonomics: 11.6
    discoverability: 39.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trellisconnect-com/trellisconnect-com-2026-11-03T145047.png
security:
- kind: authentication
  name: Trellis Authentication
  slug: trellisconnect-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Trellis Domain Security
  slug: trellisconnect-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trellisconnect-com
tags:
- Insurance
- Car Insurance
- Licensed Agency
- AI Assistant
website: https://savvy.insure
---
