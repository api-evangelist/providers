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
- group: auth
  href: https://artifacts.apis.io/mckesson/security/mckesson-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mckesson-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mckesson/security/mckesson-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mckesson-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mckesson
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mckesson
- group: company
  title: ''
  type: Website
  url: https://www.mckesson.com
created: '2026-03-21'
description: McKesson is a Fortune 500 healthcare company providing wholesale medical supplies and equipment, pharmaceutical distribution, and healthcare technology solutions. No public developer APIs are currently documented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mckesson.png
layout: provider
modified: '2026-04-28'
name: McKesson
nav: Providers
network: true
overview: McKesson is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Distribution, Fortune 500, Healthcare, Medical Supplies, and Pharmaceuticals.
press:
- date: ''
  title: Artificial Intelligence at McKesson - Three Use Cases
  url: https://emerj.com/artificial-intelligence-at-mckesson-three-use-cases/
- date: ''
  title: AI in Community Oncology
  url: https://www.mckesson.com/stories-insights/ai-in-community-oncology/
- date: ''
  title: Technology Solutions for Specialty Practices
  url: https://www.mckesson.com/specialty/technology-solutions-specialty-practices/
- date: ''
  title: Reducing Administrative Burden with AI Tools
  url: https://www.mckesson.com/stories-insights/reducing-administrative-burden-with-ai-tools/
- date: ''
  title: McKesson ties AI, automation, specialty tech to Q3 sales ...
  url: https://www.digitalcommerce360.com/2026/02/05/mckesson-ai-automation-specialty-tech-q3-sales/
random_paper: 27
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.74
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mckesson/mckesson-2026-06-20T185100.png
security:
- kind: domain-security
  name: McKesson Domain Security
  slug: mckesson-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: McKesson Vulnerability Disclosure
  slug: mckesson-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: mckesson
tags:
- Distribution
- Fortune 500
- Healthcare
- Medical Supplies
- Pharmaceuticals
website: https://www.mckesson.com
---
