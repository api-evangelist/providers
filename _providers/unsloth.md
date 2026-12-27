---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/unsloth/plans/unsloth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unsloth-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/unsloth/security/unsloth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unsloth-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://unsloth.ai
- group: docs
  title: Documentation
  type: Documentation
  url: https://unsloth.ai/docs
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://unsloth.ai/docs/get-started/fine-tuning-for-beginners
- group: company
  title: Blog
  type: Blog
  url: https://unsloth.ai/blog
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/unslothai
- group: operate
  title: Support (Discord Community)
  type: Support
  url: https://discord.com/invite/unsloth
- group: operate
  title: Contact
  type: Contact
  url: https://unsloth.ai/contact
- group: commercial
  title: Pricing
  type: Pricing
  url: https://unsloth.ai/pricing
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://unsloth.ai/terms
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://unsloth.ai/privacy
- group: company
  title: Newsletter
  type: Newsletter
  url: https://unslothai.substack.com/
- group: other
  title: Hugging Face Organization
  type: ModelHub
  url: https://huggingface.co/unsloth
- group: operate
  title: Release Notes (GitHub Releases)
  type: ChangeLog
  url: https://github.com/unslothai/unsloth/releases
- group: operate
  href: https://artifacts.apis.io/unsloth/changelog/unsloth-changelog.yml
  title: Changelog Artifact
  type: ChangeLog
  url: changelog/unsloth-changelog.yml
- group: build
  href: https://artifacts.apis.io/unsloth/packages/unsloth-packages.yml
  title: Packages
  type: Packages
  url: packages/unsloth-packages.yml
- group: build
  href: https://artifacts.apis.io/unsloth/packages/unsloth-packages.yml
  title: SDKs
  type: SDKs
  url: packages/unsloth-packages.yml
- group: agent
  href: https://artifacts.apis.io/unsloth/llms/unsloth-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/unsloth-llms.txt
- group: agent
  href: https://artifacts.apis.io/unsloth/well-known/unsloth-well-known.yml
  title: Well-Known Index
  type: WellKnown
  url: well-known/unsloth-well-known.yml
- group: design
  href: https://artifacts.apis.io/unsloth/conformance/unsloth-conformance.yml
  title: Conformance
  type: Conformance
  url: conformance/unsloth-conformance.yml
- group: build
  href: https://artifacts.apis.io/unsloth/cli/unsloth-cli.yml
  title: CLI
  type: CLI
  url: cli/unsloth-cli.yml
- group: auth
  href: https://artifacts.apis.io/unsloth/authentication/unsloth-authentication.yml
  title: Authentication
  type: Authentication
  url: authentication/unsloth-authentication.yml
- group: design
  href: https://artifacts.apis.io/unsloth/lifecycle/unsloth-lifecycle.yml
  title: Lifecycle
  type: Lifecycle
  url: lifecycle/unsloth-lifecycle.yml
created: '2026-07-17'
description: Unsloth is an open-source framework for fine-tuning, reinforcement learning, and running large language models locally. Its Python library trains 500+ models (text, vision, audio, embeddings) roughly 2x faster with up to 70-80% less VRAM via custom Triton kernels and dynamic quantization, and Unsloth Studio provides a local, browser-based GUI for no-code training and chat. Models loaded in Unsloth are exposed through an authenticated, OpenAI-compatible local API endpoint (llama-server) so agents like Claude Code, Codex, and standard OpenAI/Anthropic SDKs can use them; there is no hosted SaaS API. Backed by Lightspeed Venture Partners.
image: https://unsloth.ai/cgi/image/unsloth_logo_no_shadow_KgfOV6keeBZnffQsKUny3.png
layout: provider
mcp_servers:
- description: Remote MCP server at unsloth.ai over HTTP; 4 tools listed.
  name: Unsloth MCP Server
  slug: unsloth
modified: '2026-07-21'
name: Unsloth
nav: Providers
network: true
overview: 'Unsloth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM Fine-Tuning, Machine Learning, and Open Source.


  Unsloth''s developer surface includes documentation, getting-started guide, engineering blog, support, pricing, changelog, CLI, and 17 more developer resources.'
plans:
- name: Unsloth Plans Pricing
  plan_count: 3
  slug: unsloth-plans-pricing
random_paper: 21
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 30.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.88
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 58.3
    operational_transparency: 19.0
  previous_composite: 30.9
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unsloth/unsloth-2026-09-02T164959.png
security:
- kind: authentication
  name: Unsloth Authentication
  slug: unsloth-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Unsloth Domain Security
  slug: unsloth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unsloth
tags:
- Company
- Artificial Intelligence
- LLM Fine-Tuning
- Machine Learning
- Open Source
- Reinforcement Learning
- Quantization
- Local AI
- Developer Tools
website: https://unsloth.ai
---
