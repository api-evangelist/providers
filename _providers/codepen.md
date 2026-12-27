---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Standard oEmbed endpoint that returns a rich embed payload (iframe HTML, thumbnail URL, author metadata) for any public CodePen Pen URL. Supports JSON and JSONP response formats and an optional height
  name: CodePen oEmbed API
  slug: oembed
- description: Client-side JavaScript API for rendering and lazy-loading embedded Pens on external web pages. Uses the global window.__CPEmbed() function with data-* attributes on a .codepen div to control height, t
  name: CodePen Embed API
  slug: embed
- description: HTTP POST endpoint that accepts JSON-encoded code and configuration and opens a new (unsaved) Pen in the CodePen editor pre-populated with that content. Supports HTML, CSS, and JS content fields, prep
  name: CodePen POST to Prefill API
  slug: post-to-prefill
- description: Declarative embed API that transforms existing code blocks on a web page into live, interactive CodePen sandboxes without requiring users to navigate away. Code is supplied via data-prefill JSON attri
  name: CodePen Prefill Embeds API
  slug: prefill-embeds
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/codepen/security/codepen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codepen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codepen.io
- group: docs
  title: ''
  type: Documentation
  url: https://blog.codepen.io/documentation/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codepen
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/codepen
- group: company
  title: ''
  type: Blog
  url: https://blog.codepen.io
- group: commercial
  title: ''
  type: Pricing
  url: https://codepen.io/pricing
- group: other
  title: ''
  type: X
  url: https://twitter.com/CodePen
- group: commercial
  href: https://artifacts.apis.io/codepen/plans/codepen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codepen-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/codepen/rate-limits/codepen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codepen-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codepen/finops/codepen-finops.yml
  title: ''
  type: FinOps
  url: finops/codepen-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/codepen/codepen-plugin
created: '2026-06-12'
description: CodePen is a social development environment for front-end designers and developers, offering a browser-based playground for writing and sharing HTML, CSS, and JavaScript. The platform allows users to create "Pens" (interactive code snippets) and share them publicly or privately. CodePen provides developer-facing APIs including an Embed API for displaying Pens on external sites, a POST to Prefill API for programmatically opening the Pen editor with pre-populated code, Prefill Embeds for transforming existing code blocks into interactive sandboxes, and an oEmbed endpoint for standard embed discovery. The platform is widely used by educators, tutorial authors, and documentation teams who need live, interactive code examples embedded in external pages.
finops:
- has_sources: true
  method: generated
  name: CodePen Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: codepen-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/codepen.png
jsonld:
- class_count: 0
  name: Codepen Context
  property_count: 37
  slug: codepen-context
layout: provider
modified: '2026-06-12'
name: CodePen
nav: Providers
network: true
overview: 'CodePen is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Tools, Front-End Development, Code Playground, Embed, and Education.


  The CodePen catalog on APIs.io includes 1 JSON-LD context.


  CodePen''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: CodePen Plans Pricing
  plan_count: 5
  slug: codepen-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: CodePen Rate Limits
  slug: codepen-rate-limits
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 18.4
      score: 8.0
      weight: 0.15
    base: 18.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 17.9
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/codepen/codepen-2026-06-20T174703.png
security:
- kind: domain-security
  name: CodePen Domain Security
  slug: codepen-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: codepen
tags:
- Developer Tools
- Front-End Development
- Code Playground
- Embed
- Education
website: https://codepen.io
---
