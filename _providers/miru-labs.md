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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://miru-labs.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/miru-labs
- group: auth
  href: https://artifacts.apis.io/miru-labs/security/miru-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/miru-labs-domain-security.yml
created: '2026-07-17'
description: Miru Labs is a San Francisco / Bay Area cybersecurity startup founded in 2024 by Eoghan McKee, Quang Pham, and David Pigott, building a graph-native investigation and insider-threat prevention platform. Miru unifies cloud and endpoint sources into a living graph so human analysts and AI agents can investigate together, using behavioral intelligence to distinguish malicious intent from accidental violations and an "Agentic Dispatch" capability that runs autonomous investigations that triage, escalate, and counter-act across alerts and domains. The platform targets cybersecurity, trust and safety, and national-security investigation use cases, detecting AI leakage, data exfiltration, privilege escalation, reconnaissance, and espionage, and generating legal-grade case reports. The company raised a $2.7M pre-seed round led by Dreamcraft and Cadenza alongside Seedcamp, with participation from Inovia, Notion, and Alphagraph. It was added to the API Evangelist network as a Seedcamp
  portfolio lead; as of this pass Miru publishes no public API, developer portal, documentation, or GitHub organization.
image: https://raw.githubusercontent.com/api-evangelist/miru-labs/refs/heads/main/miru-labs.png
layout: provider
modified: '2026-07-20'
name: Miru Labs
nav: Providers
network: true
overview: Miru Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security, Insider Threat, and Investigations.
random_paper: 28
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
  coverage:
    artifact_dirs: 4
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/miru-labs/miru-labs-2026-08-07T183728.png
security:
- kind: domain-security
  name: Miru Labs Domain Security
  slug: miru-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: miru-labs
tags:
- Company
- Cybersecurity
- Security
- Insider Threat
- Investigations
- Threat Detection
- Agents
- Trust and Safety
website: https://miru-labs.com
---
