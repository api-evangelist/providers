---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 0
common:
- group: other
  title: ''
  type: DomainForSale
  url: https://www.afternic.com/forsale/ecomom.com
created: '2026-07-17'
description: EcoMom was surfaced as a portfolio company of 500 Global and added to the API Evangelist network as a stub lead for enrichment. Enrichment probing on 2026-07-20 found no operating company surface behind the ecomom.com domain. The domain's nameservers are ns1/ns2.afternic.com and every request to ecomom.com issues a 307 redirect to an Afternic listing headlined "The domain name ecomom.com is for sale!" with no published price. The host serves a wildcard soft-200 parking page - arbitrary paths, including a deliberately nonsense control path, all return HTTP 200 with text/html that redirects to /lander - so the 200 status codes returned for /.well-known/security.txt, /.well-known/openid-configuration, /.well-known/oauth-authorization-server, /.well-known/api-catalog, /.well-known/ai-plugin.json, /llms.txt and /openapi.json are parking artifacts and not real documents. The api, developer, docs and www subdomains resolve to the same two parking IPs. There is no developer portal,
  no documentation, no specification and no API surface to catalog, so no enrichment artifacts were written for this company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ecomom.png
layout: provider
modified: '2026-07-20'
name: EcoMom
nav: Providers
network: true
overview: EcoMom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 500 Global, Defunct, Domain For Sale, and E-Commerce.
random_paper: 0
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 2
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ecomom/ecomom-2026-07-25T212804.png
slug: ecomom
tags:
- Company
- 500 Global
- Defunct
- Domain For Sale
- E-Commerce
---
