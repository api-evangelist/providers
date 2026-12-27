---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://doc.raycaster.ai/
- group: agent
  href: https://artifacts.apis.io/raycaster/llms/raycaster-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raycaster-llms.txt
- group: agent
  href: https://artifacts.apis.io/raycaster/well-known/raycaster-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raycaster-well-known.yml
- group: other
  href: https://artifacts.apis.io/raycaster/hosts/raycaster-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/raycaster-hosts.yml
- group: other
  href: https://artifacts.apis.io/raycaster/vendors/raycaster-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/raycaster-vendors.yml
- group: auth
  href: https://artifacts.apis.io/raycaster/security/raycaster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raycaster-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://raycaster.ai/
- group: company
  title: ''
  type: Blog
  url: https://raycaster.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://raycaster.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://raycaster.ai/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://doc.raycaster.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://doc.raycaster.ai/sign-in
- group: operate
  title: ''
  type: Contact
  url: https://raycaster.ai/access
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/raycasterai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/raycasterai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://raycaster.ai/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Raycaster's own machine maps (raycaster.ai/llms.txt, eval.raycaster.ai/llms.txt, doc.raycaster.ai/llms.txt and its ai-catalog.json) list only benchmark pages and the Workspace app's sign-up/sign-in, no API reference, SDK or MCP server is published, and robots.txt disallows the internal /api/ path.
  evidence:
  - status: 200
    url: https://raycaster.ai/llms.txt
  - status: 200
    url: https://doc.raycaster.ai/llms.txt
  - status: 200
    url: https://doc.raycaster.ai/.well-known/ai-catalog.json
  - status: 200
    url: https://raycaster.ai/robots.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Raycaster provides AI agent benchmark evaluations with published traces and a cloud Workspace product that runs agents on user files. It serves organizations that need to execute professional workflows in regulated product domains, engineering, finance, healthcare, legal, and document‑processing tasks.
image: https://eval.raycaster.ai/og/benchmark/eval-overview.png
layout: provider
modified: '2026-12-23'
name: Raycaster
nav: Providers
network: true
overview: 'Raycaster is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Benchmarks, Cloud Workspace, Professional workflows, Biopharma, and Finance.


  Raycaster''s developer surface includes documentation, engineering blog, signup flow, and 13 more developer resources.'
plans:
- name: Raycaster Plans Pricing
  plan_count: 0
  slug: raycaster-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Raycaster Rate Limits
  slug: raycaster-rate-limits
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 12.1
      score: 11.6
      weight: 0.15
    base: 13.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Raycaster Domain Security
  slug: raycaster-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: raycaster
tags:
- AI Benchmarks
- Cloud Workspace
- Professional workflows
- Biopharma
- Finance
- Legal
- Healthcare
- Document Automation
website: https://raycaster.ai/
---
