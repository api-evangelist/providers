---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mixmode/llms/mixmode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mixmode-llms.txt
- group: agent
  href: https://artifacts.apis.io/mixmode/well-known/mixmode-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mixmode-well-known.yml
- group: other
  href: https://artifacts.apis.io/mixmode/hosts/mixmode-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mixmode-hosts.yml
- group: other
  href: https://artifacts.apis.io/mixmode/vendors/mixmode-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mixmode-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mixmode.ai/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mixmode.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mixmode.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.mixmode.ai/resources/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.mixmode.ai/blog/the-soc-reckoning
- group: auth
  href: https://artifacts.apis.io/mixmode/security/mixmode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mixmode-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mixmode.ai/
coverage:
  checked: '2026-12-16'
  detail: The MixMode website provides no developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://www.mixmode.ai/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: MixMode provides cyber defense solutions that protect organizations from frontier AI attacks. Their patented Third‑Wave AI technology detects novel AI‑generated threats, insider threats, and AI agents from day one without requiring training data, rules, or GPUs. The platform offers real‑time monitoring, threat detection, and response capabilities to secure critical assets against emerging AI‑driven risks.
image: https://cdn.prod.website-files.com/66a26b6b8afeabf469984f1a/6728c52c493843675d9372b0_Open%20Graph%20Image.webp
layout: provider
modified: '2026-12-16'
name: MixMode
nav: Providers
network: true
overview: 'MixMode is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Artificial Intelligence, Threat Detection, and Real-Time Monitoring.


  MixMode''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MixMode Domain Security
  slug: mixmode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mixmode
tags:
- Company
- Cybersecurity
- Artificial Intelligence
- Threat Detection
- Real-Time Monitoring
website: https://www.mixmode.ai/
---
