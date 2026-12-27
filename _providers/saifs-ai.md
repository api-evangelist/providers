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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/saifs-ai/mcp/saifs-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/saifs-ai-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/saifs-ai/hosts/saifs-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saifs-ai-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saifs.ai/privacy_page
- group: auth
  href: https://artifacts.apis.io/saifs-ai/security/saifs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saifs-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saifs.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://saifs.ai/mw_pricing/0
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saifs.ai/terms
- group: commercial
  href: https://artifacts.apis.io/saifs-ai/terms/saifs-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/saifs-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/saifs-ai/privacy/saifs-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/saifs-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/saifs-ai/eligibility/saifs-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/saifs-ai-eligibility.yml
coverage:
  checked: '2026-10-29'
  detail: Pricing page lists tools but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://saifs.ai/mw_pricing/0
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Saifs AI provides a suite of professional AI tools for content creation, enabling users to generate videos, images, text, and audio effortlessly. The platform offers AI video generation, text-to-video, AI sound effect generation, and image-to-video capabilities, targeting creators, marketers, and businesses seeking automated multimedia production.
image: https://multiplewords.nyc3.cdn.digitaloceanspaces.com/mw_assets/index_introduction-removebg.png
layout: provider
modified: '2026-10-29'
name: saifs-ai
nav: Providers
network: true
overview: 'saifs-ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Content Creation, Video Generation, and Image Generation.


  saifs-ai''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: saifs-ai Plans Pricing
  plan_count: 0
  slug: saifs-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: saifs-ai Rate Limits
  slug: saifs-ai-rate-limits
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 12.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.23
  coverage:
    artifact_dirs: 24
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/saifs-ai/saifs-ai-2026-11-03T142643.png
security:
- kind: authentication
  name: saifs-ai Authentication
  slug: saifs-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: saifs-ai Domain Security
  slug: saifs-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: saifs-ai
tags:
- Company
- Artificial Intelligence
- Content Creation
- Video Generation
- Image Generation
- Audio Generation
website: https://saifs.ai/
---
