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
- group: other
  href: https://artifacts.apis.io/perceptive-technologies/hosts/perceptive-technologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/perceptive-technologies-hosts.yml
- group: auth
  href: https://artifacts.apis.io/perceptive-technologies/security/perceptive-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perceptive-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.perceptive.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.perceptive.io/legal/terms
- group: company
  title: ''
  type: About
  url: https://www.perceptive.io/who-we-are
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/perceptive-io/
coverage:
  checked: '2026-12-23'
  detail: Perceptive's site at www.perceptive.io is a three-page marketing site for pre-FDA-clearance dental OCT imaging, AI and robotics prototypes, linking only to who-we-are, legal terms, LinkedIn and X, with no docs, developer, API or integrations page and no contract at any probed path.
  evidence:
  - status: 200
    url: https://www.perceptive.io
  - status: 200
    url: https://www.perceptive.io/who-we-are
  - status: 404
    url: https://www.perceptive.io/integrations
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Perceptive (perceptive.io, Perceptive Technologies, Y Combinator-backed) is a dental technology company building a handheld OCT intraoral scanner that captures 3D volumes below the gum line, AI diagnostics and treatment planning on that volumetric data, and a dental robotics system aimed at completing restorative procedures such as crowns in a single short visit. Its products are prototypes not yet cleared by the FDA, and it publishes no developer program, API or documentation.
image: https://perceptive-web.transforms.svdcdn.com/production/files/seo/og-image.png?w=1200&h=630&q=82&auto=format&fit=crop&dm=1700508083&s=2cc5368f2a520af51baf1814f4479a55
layout: provider
modified: '2026-12-23'
name: Perceptive
nav: Providers
network: true
overview: Perceptive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dental Imaging, Intraoral Scanner, AI Diagnostics, Dental Robotics, and Medical Devices.
random_paper: 8
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.43
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Perceptive Domain Security
  slug: perceptive-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: perceptive-technologies
tags:
- Dental Imaging
- Intraoral Scanner
- AI Diagnostics
- Dental Robotics
- Medical Devices
- Healthcare
website: https://www.perceptive.io
---
