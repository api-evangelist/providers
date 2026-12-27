---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/inistate-com/plans/inistate-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inistate-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://inistate.com/trust
- group: agent
  href: https://artifacts.apis.io/inistate-com/llms/inistate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inistate-com-llms.txt
- group: other
  href: https://artifacts.apis.io/inistate-com/hosts/inistate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inistate-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/inistate-com/packages/inistate-com-packages.yml
  title: ''
  type: SDKs
  url: packages/inistate-com-packages.yml
- group: build
  href: https://artifacts.apis.io/inistate-com/packages/inistate-com-packages.yml
  title: ''
  type: Packages
  url: packages/inistate-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inistate.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inistate.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inistate.com/privacyPolicy
- group: commercial
  title: ''
  type: Pricing
  url: https://inistate.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Inistate
- group: auth
  href: https://artifacts.apis.io/inistate-com/security/inistate-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inistate-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inistate-com/security/inistate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inistate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inistate.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inistate/portal-kit
coverage:
  checked: '2026-11-12'
  detail: The provider's website offers HTML pricing pages but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://inistate.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Inistate provides workflow management software that integrates people, AI, and automation to streamline operations across industries such as property agencies, field services, accounting firms, and IT service providers. The platform offers customizable templates, real‑time collaboration, and AI‑driven triage to automate tasks, track progress, and ensure compliance. It supports mobile apps, integrates with popular tools like Zapier and Make, and includes features for document handling, ticketing, and field job management, aiming to reduce paperwork and improve efficiency for teams.
image: https://inistate.com/assets/images/share/inistate.png?v=tlwiol
layout: provider
modified: '2026-11-12'
name: Inistate
nav: Providers
network: true
overview: 'Inistate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Workflows, Automation, Artificial Intelligence, Software-as-a-Service, and Property.


  Inistate''s developer surface includes pricing and 14 more developer resources.'
plans:
- name: Inistate Plans Pricing
  plan_count: 1
  slug: inistate-com-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 21.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inistate-com/inistate-com-2026-12-08T220547.png
security:
- kind: domain-security
  name: Inistate Domain Security
  slug: inistate-com-domain-security
  summary_line: TLSv1.2 · HSTS
- kind: trust-center
  name: Inistate Trust Center
  slug: inistate-com-trust-center
  summary_line: ISO 27001, HIPAA
slug: inistate-com
tags:
- Workflows
- Automation
- Artificial Intelligence
- Software-as-a-Service
- Property
- Field Service Management
website: https://inistate.com/
---
