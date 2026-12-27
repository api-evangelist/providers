---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Domain registration and management API documented at Regfish Docs.
  name: Regfish API
  slug: regfish-api
- baseURL: https://api.regfish.com
  baseurl_source: declared
  description: 'regfish API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: regfish API
  slug: regfish-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/regfish-com/plans/regfish-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/regfish-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/regfish-com/rules/regfish-com-rules.yml
  title: ''
  type: Spectral
  url: rules/regfish-com-rules.yml
- group: design
  href: https://artifacts.apis.io/regfish-com/json-ld/regfish-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/regfish-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/regfish-com/vocabulary/regfish-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/regfish-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/regfish-com/data-model/regfish-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/regfish-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/regfish-com/authentication/regfish-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/regfish-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/regfish-com/conformance/regfish-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/regfish-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/regfish-com/llms/regfish-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/regfish-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/regfish-com/well-known/regfish-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/regfish-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/regfish-com/hosts/regfish-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/regfish-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/regfish-com/packages/regfish-com-packages.yml
  title: ''
  type: SDKs
  url: packages/regfish-com-packages.yml
- group: build
  href: https://artifacts.apis.io/regfish-com/packages/regfish-com-packages.yml
  title: ''
  type: Packages
  url: packages/regfish-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://regfish.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://regfish.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://regfish.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/regfish
- group: docs
  title: ''
  type: APIReference
  url: https://docs.regfish.com/de/reference/dns/add-record/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.regfish.com/de/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.regfish.com/
- group: auth
  href: https://artifacts.apis.io/regfish-com/security/regfish-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regfish-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://regfish.com/
coverage:
  checked: '2026-11-23'
  detail: Docs site returns HTML shell and no machine‑readable OpenAPI spec.
  evidence:
  - status: 302
    url: https://docs.regfish.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Regfish GmbH, founded in 2002 and based in Giessen, Germany, provides domain registration, email, web hosting, DNS management, and related services. Operating its own network across 17 locations in 15 countries, Regfish offers API and MCP access for developers and AI agents, with features like DNSSEC, DynDNS, hidden primary nameservers, and certificate management. The company is a member of DENIC eG and accredited with EURid and nic.at, emphasizing EU/EEA data processing and high availability.
image: https://regfish.com/img/social/og/home/en.png
json_schemas:
- name: PatchDnsRrRridRequest
  property_count: 14
  slug: regfish-com-patch-dns-rr-rrid-request
- name: PatchDnsRrRridResponse
  property_count: 3
  slug: regfish-com-patch-dns-rr-rrid-response
- name: PostTlsCertificateCertificateidCancelRequest
  property_count: 1
  slug: regfish-com-post-tls-certificate-certificateid-cancel-request
- name: PostTlsCertificateCertificateidCancelResponse
  property_count: 3
  slug: regfish-com-post-tls-certificate-certificateid-cancel-response
- name: PostTlsCertificateCertificateidRevokeRequest
  property_count: 2
  slug: regfish-com-post-tls-certificate-certificateid-revoke-request
- name: PostTlsCertificateCertificateidRevokeResponse
  property_count: 3
  slug: regfish-com-post-tls-certificate-certificateid-revoke-response
jsonld:
- class_count: 6
  name: Regfish Com Context
  property_count: 21
  slug: regfish-com-context
layout: provider
modified: '2026-11-22'
name: regfish
nav: Providers
network: true
overview: 'regfish is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Domains, Email Hosting, Web Hosting, DNS, and Managed WordPress.


  The regfish catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  regfish''s developer surface includes authentication, pricing, API reference, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: regfish Plans Pricing
  plan_count: 6
  slug: regfish-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: regfish API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: regfish-com-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 36.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.98
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 37.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: regfish Authentication
  slug: regfish-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: regfish Domain Security
  slug: regfish-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: regfish-com
tags:
- Domains
- Email Hosting
- Web Hosting
- DNS
- Managed WordPress
- Agency Plans
website: https://regfish.com/
---
