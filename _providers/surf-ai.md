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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.surf.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.surf.ai/blog
- group: agent
  href: https://artifacts.apis.io/surf-ai/well-known/surf-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/surf-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/surf-ai/well-known/surf-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/surf-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/surf-ai/security/surf-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/surf-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/surf-ai/security/surf-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/surf-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/surf-ai/security/surf-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surf-ai-domain-security.yml
created: '2026-07-17'
description: Surf AI is an agentic security-operations platform that helps CISOs and modern security teams operationalize their entire program with specialized AI agents. It connects across identity, cloud, SaaS, and data systems to continuously monitor assets, surface exposures, trace issues to their owners, and drive automated remediation so teams can shrink the attack surface before it is exploited. The company integrates with 60+ security, identity, cloud, SIEM, and business tools, and is backed by Accel, Cyberstarts, and Boldstart Ventures. This API Evangelist profile was enriched from public sources; Surf AI markets an enterprise platform and does not publish a public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/surf-ai.png
layout: provider
modified: '2026-07-21'
name: Surf AI
nav: Providers
network: true
overview: 'Surf AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Security, Cybersecurity, and Security Operations.


  Surf AI''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 15.1
      score: 14.5
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.43
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/surf-ai/surf-ai-2026-09-02T161319.png
security:
- kind: domain-security
  name: Surf AI Domain Security
  slug: surf-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Surf AI Vulnerability Disclosure
  slug: surf-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: surf-ai
tags:
- Company
- Artificial Intelligence
- Security
- Cybersecurity
- Security Operations
- Exposure Management
- AI Agents
website: https://www.surf.ai/
---
