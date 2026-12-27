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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API information not found; provider site lists no developer documentation.
  name: OMNI Orthopaedics API
  slug: omni-orthopaedics-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/omni-orthopaedics/llms/omni-orthopaedics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omni-orthopaedics-llms.txt
- group: agent
  href: https://artifacts.apis.io/omni-orthopaedics/well-known/omni-orthopaedics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/omni-orthopaedics-well-known.yml
- group: other
  href: https://artifacts.apis.io/omni-orthopaedics/hosts/omni-orthopaedics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omni-orthopaedics-hosts.yml
- group: other
  href: https://artifacts.apis.io/omni-orthopaedics/vendors/omni-orthopaedics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/omni-orthopaedics-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orthounitedohio.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://orthounitedohio.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/omni-orthopaedics/security/omni-orthopaedics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omni-orthopaedics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orthounitedohio.com/
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.orthounitedohio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: OMNI Orthopaedics is a medical device and orthopaedic solutions company focused on innovative implant technologies and surgical tools. The firm develops advanced orthopedic implants, instrumentation, and digital health platforms to improve patient outcomes and streamline surgical workflows. While detailed public information is limited, the company is listed on secondary market platforms for private equity trading, indicating it operates as a private entity within the medical technology sector.
image: https://orthounitedohio.com/wp-content/uploads/2024/02/OrthoUnited-Logo_transparent-Copy.png
layout: provider
modified: '2026-12-17'
name: OMNI Orthopaedics
nav: Providers
network: true
overview: 'OMNI Orthopaedics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Physical Therapy, Surgery Centers, Pain Management, Joint Replacement, and Healthcare Services.


  OMNI Orthopaedics'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 12.1
      score: 8.6
      weight: 0.15
    base: 9.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OMNI Orthopaedics Domain Security
  slug: omni-orthopaedics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: omni-orthopaedics
tags:
- Physical Therapy
- Surgery Centers
- Pain Management
- Joint Replacement
- Healthcare Services
- Patient Care
website: https://orthounitedohio.com/
---
