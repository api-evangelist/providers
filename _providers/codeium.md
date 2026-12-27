---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://windsurf.com/'', ''status'': 308, ''note'': ''declared website redirects to https://devin.ai/desktop — a different registrable domain (windsurf.com -> devin.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: IDE plugins (VS Code, JetBrains, Vim, Emacs, Visual Studio, Sublime Text, etc.) surfacing autocomplete, chat, command, and Cascade-style agent edits backed by Codeium / Windsurf inference. There is no
  name: Codeium / Windsurf Plugins
  slug: plugins
- description: Enterprise / self-hosted SKU with admin dashboards, RBAC, analytics, and SSO. Sold as Windsurf Enterprise; legacy "Codeium for Enterprise" branding still appears in Windsurf navigation.
  name: Codeium for Enterprise (Windsurf Enterprise)
  slug: enterprise
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/codeium/security/codeium-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codeium-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codeium/security/codeium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codeium-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Exafunction
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/codeiumdev
- group: company
  title: ''
  type: Website
  url: https://windsurf.com/
- group: company
  title: ''
  type: LegacyWebsite
  url: https://codeium.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.windsurf.com/
- group: commercial
  href: https://artifacts.apis.io/codeium/plans/codeium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codeium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/codeium/rate-limits/codeium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codeium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codeium/finops/codeium-finops.yml
  title: ''
  type: FinOps
  url: finops/codeium-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://windsurf.com/integrations
created: '2026-05-08'
description: Codeium has been rebranded as Windsurf. The codeium.com URL now redirects to windsurf.com. The legacy Codeium product offered AI-powered code completion, search, and chat across IDEs (VS Code, JetBrains, Vim, Emacs, etc.). Codeium for Enterprise lives on as the enterprise / self-host SKU within Windsurf, alongside the Windsurf Editor and Plugins.
finops:
- has_sources: true
  method: generated
  name: Codeium Finops
  primary_unit: ''
  service_category: AI
  slug: codeium-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/codeium.png
layout: provider
modified: '2026-05-08'
name: Codeium
nav: Providers
network: true
overview: 'Codeium is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Developer Tools, Code Completion, IDE, and Windsurf.


  Codeium''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: Codeium Plans Pricing
  plan_count: 1
  slug: codeium-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Codeium Rate Limits
  slug: codeium-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 15.1
      score: 14.5
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 10.8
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
screenshot: https://apis.io/screenshots/codeium/codeium-2026-06-20T174702.png
security:
- kind: domain-security
  name: Codeium Domain Security
  slug: codeium-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Codeium Vulnerability Disclosure
  slug: codeium-vulnerability-disclosure
  summary_line: no policy recorded
slug: codeium
tags:
- Artificial Intelligence
- Developer Tools
- Code Completion
- IDE
- Windsurf
- Rebranded
website: https://windsurf.com/
---
