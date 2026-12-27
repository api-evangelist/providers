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
- group: design
  href: https://artifacts.apis.io/elythea/conformance/elythea-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elythea-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elythea/llms/elythea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elythea-llms.txt
- group: other
  href: https://artifacts.apis.io/elythea/hosts/elythea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elythea-hosts.yml
- group: other
  href: https://artifacts.apis.io/elythea/vendors/elythea-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elythea-vendors.yml
- group: auth
  href: https://artifacts.apis.io/elythea/security/elythea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elythea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elythea.org/
- group: company
  title: ''
  type: Blog
  url: https://elythea.org/blog
- group: auth
  title: ''
  type: Compliance
  url: https://trust.elythea.org/
created: '2026-12-15'
description: 'Elythea is a Y Combinator-backed healthcare company that provides a HIPAA-compliant voice AI agent ("Thea") for Medicare Advantage, Medicaid managed care and state Medicaid programs, as well as BPOs and call centers. Thea calls plan members in their own language (English, Spanish and many more) to run welcome calls, health risk assessments, CAHPS surveys, HEDIS gap closure, annual wellness visits, Medicaid renewals, pharmacy and maternal outreach and disenrollment saves, then warm-transfers members who need a person to the plan''s team. Elythea delivers this as a fully managed service: plans drop member lists over SFTP and receive member-level return files, with no integration or public developer API advertised on its site.'
image: https://storage.googleapis.com/gpt-engineer-file-uploads/lVSAJLkRyPY98eDNHvbi8rZ3yOI3/social-images/social-1761039350922-download%20(1).png
layout: provider
modified: '2026-12-15'
name: Elythea
nav: Providers
network: true
overview: 'Elythea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Voice AI, Medicare, and Medicaid.


  Elythea''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Elythea Plans Pricing
  plan_count: 0
  slug: elythea-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Elythea Rate Limits
  slug: elythea-rate-limits
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 12.1
      score: 9.2
      weight: 0.15
    base: 9.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.03
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.1
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elythea Domain Security
  slug: elythea-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: elythea
tags:
- Company
- Healthcare
- Voice AI
- Medicare
- Medicaid
- Health Plans
- Member Engagement
- Artificial Intelligence
website: https://elythea.org/
---
