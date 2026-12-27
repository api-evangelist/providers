---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/atlasclose-com/hosts/atlasclose-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlasclose-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/atlasclose-com/vendors/atlasclose-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atlasclose-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/atlasclose-com/security/atlasclose-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlasclose-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlasclose.com/
- group: company
  title: ''
  type: Blog
  url: https://atlasclose.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://atlasclose.com/onboarding.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atlasclose.com/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atlasclose.com/privacy.html
- group: operate
  title: ''
  type: Support
  url: mailto:brown_clinton@msn.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atlaslaw2026/Atlas-Public-Docket
- group: commercial
  href: https://artifacts.apis.io/atlasclose-com/terms/atlasclose-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atlasclose-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atlasclose-com/privacy/atlasclose-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atlasclose-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atlasclose-com/eligibility/atlasclose-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atlasclose-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atlasclose-com/ai-preferences/atlasclose-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atlasclose-com-ai-preferences.yml
coverage:
  checked: '2026-11-02'
  detail: AtlasClose does not provide a public API; no OpenAPI, AsyncAPI, GraphQL, or other contract was found on its website or API subdomains.
  evidence:
  - status: 404
    url: https://atlasclose.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-01'
description: AtlasClose MCP is an experimental governance layer for AI agents, providing authorization, enforcement, and audit recording of agent actions. It offers a controlled environment where AI agents begin with no authority and must request permissions, with decisions logged in a hash‑chained record for tamper detection. The platform is experimental, not production‑certified, and uses synthetic data for demonstrations.
image: https://atlasclose.com/compass-logo.svg
layout: provider
modified: '2026-11-01'
name: AtlasClose
nav: Providers
network: true
overview: 'AtlasClose is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Governance, Experimental, MCP, and Control.


  AtlasClose''s developer surface includes engineering blog, getting-started guide, support, and 11 more developer resources.'
random_paper: 31
rate_limits:
- limit_count: 0
  name: AtlasClose Rate Limits
  slug: atlasclose-com-rate-limits
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 15.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.51
  coverage:
    artifact_dirs: 25
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atlasclose-com/atlasclose-com-2026-12-08T193146.png
security:
- kind: authentication
  name: AtlasClose Authentication
  slug: atlasclose-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AtlasClose Domain Security
  slug: atlasclose-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atlasclose-com
tags:
- Artificial Intelligence
- Governance
- Experimental
- MCP
- Control
website: https://atlasclose.com/
---
